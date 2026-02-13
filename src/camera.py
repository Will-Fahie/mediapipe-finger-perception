import cv2
from config import CAMERA_INDEX, CAMERA_WIDTH, CAMERA_HEIGHT


class CameraCapture:
    """Handles camera capture and frame reading."""

    def __init__(self):
        self.cap = None

    def initialize(self):
        """Initialize the camera."""
        self.cap = cv2.VideoCapture(CAMERA_INDEX)

        if not self.cap.isOpened():
            raise RuntimeError(
                "Cannot access camera. Please check:\n"
                "1. Camera is not being used by another application\n"
                "2. Camera permissions are granted in System Preferences > "
                "Security & Privacy > Camera"
            )

        # Set camera resolution
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, CAMERA_WIDTH)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, CAMERA_HEIGHT)

        return self

    def read_frame(self):
        """Read and return a frame from the camera."""
        if self.cap is None:
            raise RuntimeError("Camera not initialized. Call initialize() first.")

        success, frame = self.cap.read()

        if not success:
            return None

        # Flip frame horizontally for mirror effect
        frame = cv2.flip(frame, 1)
        return frame

    def release(self):
        """Release the camera resource."""
        if self.cap is not None:
            self.cap.release()
