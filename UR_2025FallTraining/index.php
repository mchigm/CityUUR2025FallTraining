<?php
// index.php

// Configuration
$uploadDir = __DIR__ . '/uploads/';
$screenshotDir = __DIR__ . '/screenshots/';
@mkdir($uploadDir, 0777, true);
@mkdir($screenshotDir, 0777, true);

// Helper: Send JSON response
function send_json($data, $code = 200) {
	http_response_code($code);
	header('Content-Type: application/json');
	echo json_encode($data);
	exit;
}

// Upload handler
if ($_SERVER['REQUEST_METHOD'] === 'POST' && isset($_GET['upload'])) {
	if (!isset($_FILES['file'])) send_json(['error' => 'No file uploaded'], 400);
	$file = $_FILES['file'];
	$target = $uploadDir . basename($file['name']);
	if (move_uploaded_file($file['tmp_name'], $target)) {
		send_json(['success' => true, 'filename' => basename($file['name'])]);
	} else {
		send_json(['error' => 'Upload failed'], 500);
	}
}

// Download handler
if ($_SERVER['REQUEST_METHOD'] === 'GET' && isset($_GET['download'])) {
	$filename = basename($_GET['download']);
	$filepath = $uploadDir . $filename;
	if (!file_exists($filepath)) send_json(['error' => 'File not found'], 404);
	header('Content-Type: application/octet-stream');
	header('Content-Disposition: attachment; filename="' . $filename . '"');
	readfile($filepath);
	exit;
}

// Convert .stream to .mp4 and extract screenshots
if ($_SERVER['REQUEST_METHOD'] === 'POST' && isset($_GET['convert'])) {
	$filename = basename($_POST['filename'] ?? '');
	$filepath = $uploadDir . $filename;
	if (!file_exists($filepath) || pathinfo($filepath, PATHINFO_EXTENSION) !== 'stream') {
		send_json(['error' => 'Invalid file'], 400);
	}
	$mp4file = $uploadDir . pathinfo($filename, PATHINFO_FILENAME) . '.mp4';
	$screenshotPattern = $screenshotDir . pathinfo($filename, PATHINFO_FILENAME) . '_%04d.jpg';

	// Convert to mp4 using ffmpeg
	$cmd1 = "ffmpeg -y -i " . escapeshellarg($filepath) . " " . escapeshellarg($mp4file) . " 2>&1";
	$cmd2 = "ffmpeg -i " . escapeshellarg($filepath) . " -vf fps=1 " . escapeshellarg($screenshotPattern) . " 2>&1";
	exec($cmd1, $out1, $ret1);
	exec($cmd2, $out2, $ret2);

	if ($ret1 !== 0) send_json(['error' => 'Conversion failed', 'details' => $out1], 500);

	// List screenshots
	$screenshots = glob($screenshotDir . pathinfo($filename, PATHINFO_FILENAME) . '_*.jpg');
	$screenshots = array_map('basename', $screenshots);

	send_json([
		'success' => true,
		'mp4' => basename($mp4file),
		'screenshots' => $screenshots
	]);
}

// Limit upload size (16MB/sec throughput is a network/server config, not PHP code)
// You can set upload_max_filesize and post_max_size in php.ini for large files

// Default: API info
send_json([
	'api' => [
		'upload' => 'POST /?upload (file field: file)',
		'download' => 'GET /?download=filename',
		'convert' => 'POST /?convert (field: filename)',
	]
]);