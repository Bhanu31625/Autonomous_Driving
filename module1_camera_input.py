"""Module 1: Capture frames from a webcam or video using OpenCV."""

import cv2
import config


class CameraInput:
    def __init__(self, source=None):
        if source is None:
            source = config.CAMERA_SOURCE

        self.capture = cv2.VideoCapture(source)

        if not self.capture.isOpened():
            raise RuntimeError(
                "Could not open camera/video. Check CAMERA_SOURCE, "
                "camera permission, or whether another app is using the webcam."
            )

        print("[Module 1] Camera/video input started.")

    def get_frame(self):
        success, frame = self.capture.read()

        if not success:
            # For a video, this usually means it reached the end.
            return None

        return frame

    def close(self):
        if self.capture is not None:
            self.capture.release()
        print("[Module 1] Camera/video input closed.")
