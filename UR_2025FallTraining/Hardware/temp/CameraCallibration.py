import cv2
import numpy as np
import glob
import os

def calibrate_camera_from_checkerboard(
    checkerboard_size=(9, 6),
    square_size=0.025,  # Size of checkerboard squares in meters (25mm)
    camera_id=0,
    num_images=20
):
    """
    Calibrate camera using checkerboard pattern.
    
    Args:
        checkerboard_size: (width, height) number of inner corners
        square_size: Physical size of each square in meters
        camera_id: Camera device ID
        num_images: Number of images to capture for calibration
    """
    # Prepare object points
    objp = np.zeros((checkerboard_size[0] * checkerboard_size[1], 3), np.float32)
    objp[:, :2] = np.mgrid[0:checkerboard_size[0], 0:checkerboard_size[1]].T.reshape(-1, 2)
    objp *= square_size
    
    # Arrays to store object points and image points
    objpoints = []  # 3D points in real world space
    imgpoints = []  # 2D points in image plane
    
    cap = cv2.VideoCapture(camera_id)
    
    if not cap.isOpened():
        print(f"Error: Could not open camera {camera_id}")
        return
    
    print(f"Camera Calibration Tool")
    print(f"Checkerboard size: {checkerboard_size[0]}x{checkerboard_size[1]} inner corners")
    print(f"Square size: {square_size * 1000}mm")
    print(f"\nPress SPACE to capture image ({num_images} needed)")
    print(f"Press 'q' to quit")
    print(f"Press 'c' to calibrate after capturing enough images")
    
    captured = 0
    
    while captured < num_images:
        ret, frame = cap.read()
        if not ret:
            break
        
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        
        # Find checkerboard corners
        ret, corners = cv2.findChessboardCorners(gray, checkerboard_size, None)
        
        display_frame = frame.copy()
        
        if ret:
            # Refine corner detection
            corners2 = cv2.cornerSubPix(
                gray, corners, (11, 11), (-1, -1),
                criteria=(cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 30, 0.001)
            )
            
            # Draw corners
            cv2.drawChessboardCorners(display_frame, checkerboard_size, corners2, ret)
            
            cv2.putText(
                display_frame,
                "Checkerboard detected! Press SPACE to capture",
                (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 0),
                2
            )
        else:
            cv2.putText(
                display_frame,
                "No checkerboard detected",
                (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 0, 255),
                2
            )
        
        cv2.putText(
            display_frame,
            f"Captured: {captured}/{num_images}",
            (10, display_frame.shape[0] - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (255, 255, 0),
            2
        )
        
        cv2.imshow('Camera Calibration', display_frame)
        
        key = cv2.waitKey(1) & 0xFF
        
        if key == ord(' ') and ret:
            # Capture image
            objpoints.append(objp)
            imgpoints.append(corners2)
            captured += 1
            print(f"Image {captured} captured!")
        elif key == ord('q'):
            print("Calibration cancelled")
            cap.release()
            cv2.destroyAllWindows()
            return
        elif key == ord('c') and captured >= 10:
            break
    
    if captured < 10:
        print("Not enough images captured for calibration (minimum 10)")
        cap.release()
        cv2.destroyAllWindows()
        return
    
    print("\nPerforming calibration...")
    
    # Get image size
    img_size = (gray.shape[1], gray.shape[0])
    
    # Calibrate camera
    ret, camera_matrix, dist_coeffs, rvecs, tvecs = cv2.calibrateCamera(
        objpoints, imgpoints, img_size, None, None
    )
    
    if ret:
        print("\nCalibration successful!")
        print(f"\nCamera Matrix:\n{camera_matrix}")
        print(f"\nDistortion Coefficients:\n{dist_coeffs.ravel()}")
        
        # Calculate reprojection error
        mean_error = 0
        for i in range(len(objpoints)):
            imgpoints2, _ = cv2.projectPoints(
                objpoints[i], rvecs[i], tvecs[i], camera_matrix, dist_coeffs
            )
            error = cv2.norm(imgpoints[i], imgpoints2, cv2.NORM_L2) / len(imgpoints2)
            mean_error += error
        
        mean_error /= len(objpoints)
        print(f"\nMean reprojection error: {mean_error:.4f} pixels")
        
        # Save calibration
        timestamp = cv2.getTickCount()
        filename = f"camera_calibration_{timestamp}.npz"
        np.savez(
            filename,
            camera_matrix=camera_matrix,
            dist_coeffs=dist_coeffs,
            rvecs=rvecs,
            tvecs=tvecs,
            image_size=img_size,
            reprojection_error=mean_error
        )
        
        print(f"\nCalibration saved to: {filename}")
        print("Load this file in the AprilTag detector for accurate pose estimation.")
    else:
        print("Calibration failed!")
    
    cap.release()
    cv2.destroyAllWindows()

def calibrate_camera_with_apriltags(
    tag_family='tag36h11',
    tag_size=0.05,  # Physical size of ONE tag in meters (e.g., 50mm)
    tags_layout=(4, 3),  # Grid layout: 4 columns x 3 rows of tags
    tag_spacing=0.01,  # Spacing between tags in meters (e.g., 10mm gap)
    camera_id=0,
    num_images=20
):
    """
    Calibrate camera using an AprilTag grid pattern.
    
    Args:
        tag_family: AprilTag family (e.g., 'tag36h11', 'tag25h9')
        tag_size: Physical size of one tag in meters
        tags_layout: (columns, rows) number of tags in grid
        tag_spacing: Physical spacing between tags in meters
        camera_id: Camera device ID
        num_images: Number of images to capture for calibration
    """
    
    # Initialize detector
    detector = Detector(
        families=tag_family,
        nthreads=4,
        quad_decimate=1.0,
        quad_sigma=0.0,
        refine_edges=1,
        decode_sharpening=0.25
    )
    
    # Calculate 3D positions of tag corners in the grid
    # Assuming tags are arranged in a planar grid starting from tag ID 0
    def get_tag_3d_corners(tag_id, tag_size, tags_layout, tag_spacing):
        """Calculate 3D world coordinates for a tag's corners"""
        cols, rows = tags_layout
        
        # Which row and column is this tag in?
        col = tag_id % cols
        row = tag_id // cols
        
        # Calculate the tag's center position
        x_offset = col * (tag_size + tag_spacing)
        y_offset = row * (tag_size + tag_spacing)
        
        # Tag corners relative to tag center (counter-clockwise from bottom-left)
        half_size = tag_size / 2.0
        corners = np.array([
            [-half_size, -half_size, 0],  # Bottom-left
            [ half_size, -half_size, 0],  # Bottom-right
            [ half_size,  half_size, 0],  # Top-right
            [-half_size,  half_size, 0]   # Top-left
        ])
        
        # Translate to tag's position in grid
        corners[:, 0] += x_offset
        corners[:, 1] += y_offset
        
        return corners
    
    # Storage for calibration data
    objpoints = []  # 3D points in real world space
    imgpoints = []  # 2D points in image plane
    
    cap = cv2.VideoCapture(camera_id)
    
    if not cap.isOpened():
        print(f"Error: Could not open camera {camera_id}")
        return
    
    # Set resolution
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
    
    print(f"AprilTag Camera Calibration Tool")
    print(f"================================")
    print(f"Tag family: {tag_family}")
    print(f"Tag size: {tag_size * 1000}mm")
    print(f"Grid layout: {tags_layout[0]}x{tags_layout[1]} tags")
    print(f"Expected tag IDs: 0 to {tags_layout[0] * tags_layout[1] - 1}")
    print(f"\nPress SPACE to capture image ({num_images} needed)")
    print(f"Press 'q' to quit")
    print(f"Press 'c' to calibrate after capturing enough images\n")
    
    captured = 0
    total_tags_needed = tags_layout[0] * tags_layout[1]
    
    while captured < num_images:
        ret, frame = cap.read()
        if not ret:
            break
        
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        
        # Detect AprilTags
        tags = detector.detect(gray)
        
        display_frame = frame.copy()
        
        # Check if we have enough tags detected
        valid_tags = [tag for tag in tags if 0 <= tag.tag_id < total_tags_needed]
        detection_quality = len(valid_tags)
        
        # Visualize detected tags
        for tag in tags:
            # Draw corners
            corners = tag.corners.astype(int)
            
            # Color code: green if valid ID, red if invalid
            color = (0, 255, 0) if 0 <= tag.tag_id < total_tags_needed else (0, 0, 255)
            cv2.polylines(display_frame, [corners], True, color, 2)
            
            # Draw center and ID
            center = tuple(tag.center.astype(int))
            cv2.circle(display_frame, center, 5, color, -1)
            cv2.putText(
                display_frame,
                f"ID: {tag.tag_id}",
                (center[0] - 20, center[1] - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                color,
                2
            )
        
        # Status message
        if detection_quality >= total_tags_needed * 0.5:  # At least 50% of tags
            status_text = f"Good detection! {detection_quality}/{total_tags_needed} tags - Press SPACE"
            status_color = (0, 255, 0)
        elif detection_quality > 0:
            status_text = f"Partial detection: {detection_quality}/{total_tags_needed} tags"
            status_color = (0, 165, 255)
        else:
            status_text = "No tags detected - Show AprilTag grid to camera"
            status_color = (0, 0, 255)
        
        cv2.putText(
            display_frame,
            status_text,
            (10, 30),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            status_color,
            2
        )
        
        cv2.putText(
            display_frame,
            f"Captured: {captured}/{num_images}",
            (10, display_frame.shape[0] - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (255, 255, 0),
            2
        )
        
        cv2.imshow('AprilTag Calibration', display_frame)
        
        key = cv2.waitKey(1) & 0xFF
        
        if key == ord(' ') and len(valid_tags) > 0:
            # Capture image
            obj_points = []
            img_points = []
            
            for tag in valid_tags:
                # Get 3D coordinates for this tag
                tag_3d_corners = get_tag_3d_corners(
                    tag.tag_id, tag_size, tags_layout, tag_spacing
                )
                
                # Get 2D image coordinates (tag.corners)
                tag_2d_corners = tag.corners
                
                # Add to points lists
                obj_points.extend(tag_3d_corners)
                img_points.extend(tag_2d_corners)
            
            objpoints.append(np.array(obj_points, dtype=np.float32))
            imgpoints.append(np.array(img_points, dtype=np.float32))
            
            captured += 1
            print(f"Image {captured} captured with {len(valid_tags)} tags!")
            
        elif key == ord('q'):
            print("Calibration cancelled")
            cap.release()
            cv2.destroyAllWindows()
            return
        elif key == ord('c') and captured >= 10:
            break
    
    if captured < 10:
        print("Not enough images captured for calibration (minimum 10)")
        cap.release()
        cv2.destroyAllWindows()
        return
    
    print("\nPerforming calibration...")
    
    # Get image size
    img_size = (gray.shape[1], gray.shape[0])
    
    # Calibrate camera
    ret, camera_matrix, dist_coeffs, rvecs, tvecs = cv2.calibrateCamera(
        objpoints, imgpoints, img_size, None, None,
        flags=cv2.CALIB_FIX_ASPECT_RATIO
    )
    
    if ret:
        print("\n" + "="*50)
        print("Calibration Successful!")
        print("="*50)
        print(f"\nCamera Matrix:\n{camera_matrix}")
        print(f"\nDistortion Coefficients:\n{dist_coeffs.ravel()}")
        
        # Calculate reprojection error
        mean_error = 0
        for i in range(len(objpoints)):
            imgpoints2, _ = cv2.projectPoints(
                objpoints[i], rvecs[i], tvecs[i], camera_matrix, dist_coeffs
            )
            error = cv2.norm(imgpoints[i], imgpoints2, cv2.NORM_L2) / len(imgpoints2)
            mean_error += error
        
        mean_error /= len(objpoints)
        print(f"\nMean reprojection error: {mean_error:.4f} pixels")
        print("(Lower is better - typical good value: < 0.5 pixels)")
        
        # Save calibration
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"camera_calibration_apriltag_{timestamp}.npz"
        np.savez(
            filename,
            camera_matrix=camera_matrix,
            dist_coeffs=dist_coeffs,
            rvecs=rvecs,
            tvecs=tvecs,
            image_size=img_size,
            reprojection_error=mean_error,
            calibration_method='apriltag',
            tag_family=tag_family,
            tag_size=tag_size,
            tags_layout=tags_layout,
            tag_spacing=tag_spacing
        )
        
        print(f"\nCalibration saved to: {filename}")
        print("Load this file in the AprilTag detector for accurate pose estimation.")
        print("\n" + "="*50)
    else:
        print("Calibration failed!")
    
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    # You can adjust these parameters based on your checkerboard
    calibrate_camera_from_checkerboard(
        checkerboard_size=(9, 6),  # Inner corners (not squares)
        square_size=0.025,  # m squares
        camera_id=0,
        num_images=10
    )
    calibrate_camera_with_apriltags(
        tag_family='tag36h11',
        tag_size=0.025,        # m
        tags_layout=(4, 5),   # columns * rows
        tag_spacing=0.025,     # mm
        camera_id=0,
        num_images=10
    )
