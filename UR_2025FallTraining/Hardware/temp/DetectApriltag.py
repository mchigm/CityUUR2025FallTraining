import cv2
from pupil_apriltags import Detector
import numpy as np
import wx
import threading
import json
from datetime import datetime
import os

class CameraControlPanel(wx.Panel):
    """Panel for camera controls with sliders"""
    def __init__(self, parent, cap):
        super().__init__(parent)
        self.cap = cap
        
        # Create sizers
        main_sizer = wx.BoxSizer(wx.VERTICAL)
        
        # Resolution controls
        res_sizer = wx.StaticBoxSizer(wx.VERTICAL, self, "Resolution")
        
        # Width slider
        self.width_slider = self._create_slider(
            res_sizer, "Width:", 320, 1920, 640
        )
        
        # Height slider
        self.height_slider = self._create_slider(
            res_sizer, "Height:", 240, 1080, 480
        )
        
        main_sizer.Add(res_sizer, 0, wx.ALL | wx.EXPAND, 5)
        
        # Focus controls (if supported)
        focus_sizer = wx.StaticBoxSizer(wx.VERTICAL, self, "Focus")
        
        # Auto focus checkbox
        self.autofocus_cb = wx.CheckBox(self, label="Auto Focus")
        self.autofocus_cb.SetValue(True)
        self.autofocus_cb.Bind(wx.EVT_CHECKBOX, self.on_autofocus_change)
        focus_sizer.Add(self.autofocus_cb, 0, wx.ALL, 5)
        
        # Manual focus slider
        self.focus_slider = self._create_slider(
            focus_sizer, "Manual Focus:", 0, 255, 0, enabled=False
        )
        
        main_sizer.Add(focus_sizer, 0, wx.ALL | wx.EXPAND, 5)
        
        # Exposure controls (bonus)
        exposure_sizer = wx.StaticBoxSizer(wx.VERTICAL, self, "Exposure")
        
        self.auto_exposure_cb = wx.CheckBox(self, label="Auto Exposure")
        self.auto_exposure_cb.SetValue(True)
        self.auto_exposure_cb.Bind(wx.EVT_CHECKBOX, self.on_auto_exposure_change)
        exposure_sizer.Add(self.auto_exposure_cb, 0, wx.ALL, 5)
        
        self.exposure_slider = self._create_slider(
            exposure_sizer, "Exposure:", -13, -1, -6, enabled=False
        )
        
        main_sizer.Add(exposure_sizer, 0, wx.ALL | wx.EXPAND, 5)
        
        # Apply button
        apply_btn = wx.Button(self, label="Apply Resolution")
        apply_btn.Bind(wx.EVT_BUTTON, self.on_apply_resolution)
        main_sizer.Add(apply_btn, 0, wx.ALL | wx.CENTER, 5)
        
        # Status text
        self.status_text = wx.StaticText(self, label="Status: Ready")
        main_sizer.Add(self.status_text, 0, wx.ALL | wx.CENTER, 5)
        
        self.SetSizer(main_sizer)
    
    def _create_slider(self, parent_sizer, label, min_val, max_val, init_val, enabled=True):
        """Helper to create labeled slider"""
        h_sizer = wx.BoxSizer(wx.HORIZONTAL)
        
        label_text = wx.StaticText(self, label=label)
        h_sizer.Add(label_text, 0, wx.ALIGN_CENTER_VERTICAL | wx.ALL, 5)
        
        slider = wx.Slider(
            self, value=init_val, minValue=min_val, maxValue=max_val,
            style=wx.SL_HORIZONTAL | wx.SL_LABELS
        )
        slider.Enable(enabled)
        h_sizer.Add(slider, 1, wx.EXPAND | wx.ALL, 5)
        
        parent_sizer.Add(h_sizer, 0, wx.EXPAND)
        
        # Bind events for real-time updates (except resolution)
        if label not in ["Width:", "Height:"]:
            slider.Bind(wx.EVT_SLIDER, self.on_slider_change)
        
        return slider
    
    def on_slider_change(self, event):
        """Handle slider changes for focus and exposure"""
        if not self.autofocus_cb.GetValue():
            focus_val = self.focus_slider.GetValue()
            self.cap.set(cv2.CAP_PROP_FOCUS, focus_val)
        
        if not self.auto_exposure_cb.GetValue():
            exposure_val = self.exposure_slider.GetValue()
            self.cap.set(cv2.CAP_PROP_EXPOSURE, exposure_val)
    
    def on_autofocus_change(self, event):
        """Toggle autofocus"""
        is_auto = self.autofocus_cb.GetValue()
        self.focus_slider.Enable(not is_auto)
        self.cap.set(cv2.CAP_PROP_AUTOFOCUS, 1 if is_auto else 0)
        
    def on_auto_exposure_change(self, event):
        """Toggle auto exposure"""
        is_auto = self.auto_exposure_cb.GetValue()
        self.exposure_slider.Enable(not is_auto)
        self.cap.set(cv2.CAP_PROP_AUTO_EXPOSURE, 0.75 if is_auto else 0.25)
    
    def on_apply_resolution(self, event):
        """Apply resolution changes"""
        width = self.width_slider.GetValue()
        height = self.height_slider.GetValue()
        
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, width)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, height)
        
        # Get actual values (camera might not support requested resolution)
        actual_width = int(self.cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        actual_height = int(self.cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        
        self.status_text.SetLabel(
            f"Status: Resolution set to {actual_width}x{actual_height}"
        )

class AprilTagDetectorApp(wx.Frame):
    """Main application window"""
    def __init__(self):
        super().__init__(None, title="AprilTag Detector with Controls", size=(1000, 700))
        
        # Initialize variables
        self.cap = None
        self.detector = None
        self.running = False
        self.camera_matrix = None
        self.dist_coeffs = None
        self.tag_size = 0.05  # Tag size in meters (50mm default)
        self.log_file = None
        
        # Create UI
        self.create_ui()
        
        # Start detection
        self.start_detection()
        
        self.Bind(wx.EVT_CLOSE, self.on_close)
    
    def create_ui(self):
        """Create the user interface"""
        panel = wx.Panel(self)
        main_sizer = wx.BoxSizer(wx.HORIZONTAL)
        
        # Left side: Camera controls
        left_panel = wx.Panel(panel)
        left_sizer = wx.BoxSizer(wx.VERTICAL)
        
        # Camera selection
        cam_sizer = wx.BoxSizer(wx.HORIZONTAL)
        cam_sizer.Add(wx.StaticText(left_panel, label="Camera ID:"), 0, wx.ALIGN_CENTER_VERTICAL | wx.ALL, 5)
        self.camera_choice = wx.SpinCtrl(left_panel, value="0", min=0, max=10)
        cam_sizer.Add(self.camera_choice, 0, wx.ALL, 5)
        left_sizer.Add(cam_sizer, 0, wx.ALL, 5)
        
        # Tag size input
        size_sizer = wx.BoxSizer(wx.HORIZONTAL)
        size_sizer.Add(wx.StaticText(left_panel, label="Tag Size (m):"), 0, wx.ALIGN_CENTER_VERTICAL | wx.ALL, 5)
        self.tag_size_input = wx.TextCtrl(left_panel, value="0.05")
        size_sizer.Add(self.tag_size_input, 1, wx.ALL, 5)
        left_sizer.Add(size_sizer, 0, wx.EXPAND | wx.ALL, 5)
        
        # Camera calibration section
        calib_box = wx.StaticBoxSizer(wx.VERTICAL, left_panel, "Camera Calibration")
        
        load_calib_btn = wx.Button(left_panel, label="Load Calibration File")
        load_calib_btn.Bind(wx.EVT_BUTTON, self.on_load_calibration)
        calib_box.Add(load_calib_btn, 0, wx.ALL | wx.EXPAND, 5)
        
        self.calib_status = wx.StaticText(left_panel, label="Status: No calibration loaded")
        calib_box.Add(self.calib_status, 0, wx.ALL, 5)
        
        use_default_btn = wx.Button(left_panel, label="Use Default Calibration")
        use_default_btn.Bind(wx.EVT_BUTTON, self.on_use_default_calibration)
        calib_box.Add(use_default_btn, 0, wx.ALL | wx.EXPAND, 5)
        
        left_sizer.Add(calib_box, 0, wx.ALL | wx.EXPAND, 5)
        
        # Camera control panel (placeholder, will be created after camera init)
        self.control_panel_placeholder = wx.Panel(left_panel)
        left_sizer.Add(self.control_panel_placeholder, 1, wx.ALL | wx.EXPAND, 5)
        
        # Logging controls
        log_box = wx.StaticBoxSizer(wx.VERTICAL, left_panel, "Logging")
        
        self.log_checkbox = wx.CheckBox(left_panel, label="Enable Logging")
        self.log_checkbox.Bind(wx.EVT_CHECKBOX, self.on_toggle_logging)
        log_box.Add(self.log_checkbox, 0, wx.ALL, 5)
        
        self.log_status = wx.StaticText(left_panel, label="Logging: Disabled")
        log_box.Add(self.log_status, 0, wx.ALL, 5)
        
        left_sizer.Add(log_box, 0, wx.ALL | wx.EXPAND, 5)
        
        left_panel.SetSizer(left_sizer)
        main_sizer.Add(left_panel, 0, wx.EXPAND | wx.ALL, 5)
        
        # Right side: Detection info
        right_panel = wx.Panel(panel)
        right_sizer = wx.BoxSizer(wx.VERTICAL)
        
        info_label = wx.StaticText(right_panel, label="Detection Information")
        font = info_label.GetFont()
        font.PointSize += 2
        font = font.Bold()
        info_label.SetFont(font)
        right_sizer.Add(info_label, 0, wx.ALL, 5)
        
        self.info_text = wx.TextCtrl(
            right_panel,
            style=wx.TE_MULTILINE | wx.TE_READONLY | wx.TE_WORDWRAP,
            size=(400, -1)
        )
        right_sizer.Add(self.info_text, 1, wx.ALL | wx.EXPAND, 5)
        
        right_panel.SetSizer(right_sizer)
        main_sizer.Add(right_panel, 1, wx.EXPAND | wx.ALL, 5)
        
        panel.SetSizer(main_sizer)
    
    def start_detection(self):
        """Initialize and start the detection"""
        camera_id = self.camera_choice.GetValue()
        
        # Initialize camera
        self.cap = cv2.VideoCapture(camera_id)
        
        if not self.cap.isOpened():
            wx.MessageBox(f"Error: Could not open camera {camera_id}", "Error", wx.OK | wx.ICON_ERROR)
            return
        
        # Set initial resolution
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
        
        # Create camera control panel now that we have a capture object
        self.control_panel_placeholder.Destroy()
        self.control_panel = CameraControlPanel(
            self.GetChildren()[0].GetChildren()[0], self.cap
        )
        left_panel = self.GetChildren()[0].GetChildren()[0]
        left_panel.GetSizer().Insert(3, self.control_panel, 1, wx.ALL | wx.EXPAND, 5)
        left_panel.Layout()
        
        # Initialize detector
        self.detector = Detector(
            families='tag36h11',
            nthreads=4,
            quad_decimate=2.0,
            quad_sigma=0.0,
            refine_edges=1,
            decode_sharpening=0.25
        )
        
        # Start detection thread
        self.running = True
        self.detection_thread = threading.Thread(target=self.detection_loop, daemon=True)
        self.detection_thread.start()
    
    def detection_loop(self):
        """Main detection loop running in separate thread"""
        while self.running:
            ret, frame = self.cap.read()
            if not ret:
                continue
            
            # Convert to grayscale
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            
            # Detect tags
            tags = self.detector.detect(
                gray,
                estimate_tag_pose=self.camera_matrix is not None,
                camera_params=(
                    self.camera_matrix[0, 0],  # fx
                    self.camera_matrix[1, 1],  # fy
                    self.camera_matrix[0, 2],  # cx
                    self.camera_matrix[1, 2]   # cy
                ) if self.camera_matrix is not None else None,
                tag_size=float(self.tag_size_input.GetValue()) if self.camera_matrix is not None else None
            )
            
            # Visualize and process tags
            info_lines = [f"Tags detected: {len(tags)}\n"]
            
            for tag in tags:
                # Draw corners
                corners = tag.corners.astype(int)
                cv2.polylines(frame, [corners], True, (0, 255, 0), 2)
                
                # Draw center
                center = tuple(tag.center.astype(int))
                cv2.circle(frame, center, 5, (0, 0, 255), -1)
                
                # Draw ID
                text = f"ID: {tag.tag_id}"
                self._draw_text_with_background(frame, text, (center[0], center[1] - 10))
                
                # Calculate and display distance if pose estimation is available
                distance_text = ""
                if self.camera_matrix is not None and hasattr(tag, 'pose_t'):
                    # Calculate distance from camera
                    distance = np.linalg.norm(tag.pose_t)
                    distance_text = f"Dist: {distance:.3f}m"
                    self._draw_text_with_background(
                        frame, distance_text, (center[0], center[1] + 20), scale=0.5
                    )
                    
                    # Draw 3D axes
                    self._draw_axes(frame, tag)
                    
                    # Add to info
                    info_lines.append(
                        f"\nTag ID {tag.tag_id}:\n"
                        f"  Distance: {distance:.3f} m\n"
                        f"  Position (x,y,z): ({tag.pose_t[0][0]:.3f}, {tag.pose_t[1][0]:.3f}, {tag.pose_t[2][0]:.3f})\n"
                        f"  Decision margin: {tag.decision_margin:.2f}\n"
                    )
                    
                    # Log if enabled
                    if self.log_file:
                        self._log_detection(tag, distance)
                else:
                    info_lines.append(
                        f"\nTag ID {tag.tag_id}:\n"
                        f"  Center: ({int(tag.center[0])}, {int(tag.center[1])})\n"
                        f"  Decision margin: {tag.decision_margin:.2f}\n"
                    )
            
            # Update info text
            wx.CallAfter(self.info_text.SetValue, "".join(info_lines))
            
            # Display frame
            cv2.imshow('AprilTag Detection', frame)
            
            if cv2.waitKey(1) & 0xFF == ord('q'):
                wx.CallAfter(self.Close)
                break
    
    def _draw_text_with_background(self, frame, text, pos, scale=0.6, thickness=2):
        """Draw text with a background rectangle"""
        font = cv2.FONT_HERSHEY_SIMPLEX
        (text_width, text_height), baseline = cv2.getTextSize(text, font, scale, thickness)
        
        # Draw background
        cv2.rectangle(
            frame,
            (pos[0] - 5, pos[1] - text_height - 5),
            (pos[0] + text_width + 5, pos[1] + baseline + 5),
            (0, 0, 0),
            -1
        )
        
        # Draw text
        cv2.putText(frame, text, pos, font, scale, (255, 255, 255), thickness)
    
    def _draw_axes(self, frame, tag):
        """Draw 3D coordinate axes on the tag"""
        if not hasattr(tag, 'pose_R') or not hasattr(tag, 'pose_t'):
            return
        
        # Define axis points in 3D (length = half tag size)
        axis_length = float(self.tag_size_input.GetValue()) * 0.5
        axis_points = np.float32([
            [0, 0, 0],
            [axis_length, 0, 0],  # X axis (red)
            [0, axis_length, 0],  # Y axis (green)
            [0, 0, axis_length]   # Z axis (blue)
        ]).reshape(-1, 3, 1)
        
        # Project 3D points to 2D
        rvec, _ = cv2.Rodrigues(tag.pose_R)
        tvec = tag.pose_t
        
        img_points, _ = cv2.projectPoints(
            axis_points,
            rvec,
            tvec,
            self.camera_matrix,
            self.dist_coeffs
        )
        
        img_points = img_points.reshape(-1, 2).astype(int)
        
        # Draw axes
        origin = tuple(img_points[0])
        cv2.line(frame, origin, tuple(img_points[1]), (0, 0, 255), 3)  # X - Red
        cv2.line(frame, origin, tuple(img_points[2]), (0, 255, 0), 3)  # Y - Green
        cv2.line(frame, origin, tuple(img_points[3]), (255, 0, 0), 3)  # Z - Blue
    
    def _log_detection(self, tag, distance):
        """Log detection data to file"""
        log_entry = {
            "timestamp": datetime.utcnow().isoformat(),
            "tag_id": int(tag.tag_id),
            "distance": float(distance),
            "position": {
                "x": float(tag.pose_t[0][0]),
                "y": float(tag.pose_t[1][0]),
                "z": float(tag.pose_t[2][0])
            },
            "center_px": {
                "x": float(tag.center[0]),
                "y": float(tag.center[1])
            },
            "decision_margin": float(tag.decision_margin)
        }
        
        self.log_file.write(json.dumps(log_entry) + "\n")
        self.log_file.flush()
    
    def on_load_calibration(self, event):
        """Load camera calibration from file"""
        with wx.FileDialog(
            self,
            "Load Camera Calibration",
            wildcard="NumPy files (*.npz)|*.npz",
            style=wx.FD_OPEN | wx.FD_FILE_MUST_EXIST
        ) as dialog:
            if dialog.ShowModal() == wx.ID_OK:
                try:
                    data = np.load(dialog.GetPath())
                    self.camera_matrix = data['camera_matrix']
                    self.dist_coeffs = data['dist_coeffs']
                    self.calib_status.SetLabel("Status: Calibration loaded successfully")
                    wx.MessageBox("Camera calibration loaded successfully!", "Success", wx.OK | wx.ICON_INFORMATION)
                except Exception as e:
                    wx.MessageBox(f"Error loading calibration: {str(e)}", "Error", wx.OK | wx.ICON_ERROR)
    
    def on_use_default_calibration(self, event):
        """Use default/estimated camera calibration"""
        # Get current frame size
        width = int(self.cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(self.cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        
        # Create approximate calibration matrix
        # Assuming typical webcam FOV of ~60-70 degrees
        focal_length = width  # Rough approximation
        
        self.camera_matrix = np.array([
            [focal_length, 0, width / 2],
            [0, focal_length, height / 2],
            [0, 0, 1]
        ], dtype=np.float64)
        
        self.dist_coeffs = np.zeros((5, 1))  # Assume no distortion
        
        self.calib_status.SetLabel(f"Status: Using default calibration ({width}x{height})")
        wx.MessageBox(
            "Using default calibration parameters.\n"
            "For accurate pose estimation, please calibrate your camera.",
            "Default Calibration",
            wx.OK | wx.ICON_INFORMATION
        )
    
    def on_toggle_logging(self, event):
        """Toggle logging on/off"""
        if self.log_checkbox.GetValue():
            # Start logging
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            log_filename = f"apriltag_detections_{timestamp}.jsonl"
            
            try:
                self.log_file = open(log_filename, 'a')
                self.log_status.SetLabel(f"Logging: {log_filename}")
                
                # Write header
                header = {
                    "log_start": datetime.utcnow().isoformat(),
                    "tag_size_m": float(self.tag_size_input.GetValue()),
                    "has_calibration": self.camera_matrix is not None
                }
                self.log_file.write(json.dumps(header) + "\n")
                self.log_file.flush()
            except Exception as e:
                wx.MessageBox(f"Error starting log: {str(e)}", "Error", wx.OK | wx.ICON_ERROR)
                self.log_checkbox.SetValue(False)
        else:
            # Stop logging
            if self.log_file:
                self.log_file.close()
                self.log_file = None
            self.log_status.SetLabel("Logging: Disabled")
    
    def on_close(self, event):
        """Clean up on close"""
        self.running = False
        
        if self.log_file:
            self.log_file.close()
        
        if self.cap:
            self.cap.release()
        
        cv2.destroyAllWindows()
        self.Destroy()

def main():
    """Main entry point"""
    app = wx.App()
    frame = AprilTagDetectorApp()
    frame.Show()
    app.MainLoop()

if __name__ == "__main__":
    main()