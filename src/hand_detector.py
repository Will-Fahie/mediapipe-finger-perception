import cv2
import numpy as np
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
from config import MAX_NUM_HANDS, MIN_DETECTION_CONFIDENCE, MIN_TRACKING_CONFIDENCE


class HandDetector:
    """Detects hands and extracts landmarks using MediaPipe."""

    def __init__(self):
        # Create HandLandmarker options
        base_options = python.BaseOptions(model_asset_path='hand_landmarker.task')
        options = vision.HandLandmarkerOptions(
            base_options=base_options,
            running_mode=vision.RunningMode.VIDEO,
            num_hands=MAX_NUM_HANDS,
            min_hand_detection_confidence=MIN_DETECTION_CONFIDENCE,
            min_tracking_confidence=MIN_TRACKING_CONFIDENCE
        )

        self.landmarker = vision.HandLandmarker.create_from_options(options)
        self.timestamp_ms = 0

    def detect(self, frame):
        """
        Detect hands in the frame and return landmarks.

        Args:
            frame: BGR image from camera

        Returns:
            tuple: (landmarks_list, handedness_list, annotated_frame)
                - landmarks_list: List of hand landmarks (None if no hands detected)
                - handedness_list: List of handedness ("Left" or "Right")
                - annotated_frame: Frame with hand skeleton drawn
        """
        # Convert BGR to RGB for MediaPipe
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        # Create MediaPipe Image
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_frame)

        # Detect hands
        self.timestamp_ms += 1
        results = self.landmarker.detect_for_video(mp_image, self.timestamp_ms)

        # Draw hand landmarks on the frame
        annotated_frame = frame.copy()

        landmarks_list = []
        handedness_list = []

        if results.hand_landmarks:
            for hand_landmarks, handedness in zip(
                results.hand_landmarks,
                results.handedness
            ):
                # Convert landmarks to format expected by finger counter
                # Create a simple object to hold landmarks
                class LandmarksWrapper:
                    def __init__(self, landmarks):
                        self.landmark = landmarks

                landmarks_wrapper = LandmarksWrapper(hand_landmarks)
                landmarks_list.append(landmarks_wrapper)

                # Get handedness label (swap because camera is mirrored)
                detected_hand = handedness[0].category_name
                # Swap left/right because the video is flipped
                mirrored_hand = "Left" if detected_hand == "Right" else "Right"
                handedness_list.append(mirrored_hand)

                # Draw landmarks on frame using OpenCV
                h, w, _ = annotated_frame.shape

                # Draw connections
                connections = [
                    (0, 1), (1, 2), (2, 3), (3, 4),  # Thumb
                    (0, 5), (5, 6), (6, 7), (7, 8),  # Index
                    (0, 9), (9, 10), (10, 11), (11, 12),  # Middle
                    (0, 13), (13, 14), (14, 15), (15, 16),  # Ring
                    (0, 17), (17, 18), (18, 19), (19, 20),  # Pinky
                    (5, 9), (9, 13), (13, 17)  # Palm
                ]

                for connection in connections:
                    start_idx, end_idx = connection
                    start_point = hand_landmarks[start_idx]
                    end_point = hand_landmarks[end_idx]

                    start_coords = (int(start_point.x * w), int(start_point.y * h))
                    end_coords = (int(end_point.x * w), int(end_point.y * h))

                    cv2.line(annotated_frame, start_coords, end_coords, (0, 255, 0), 2)

                # Draw landmarks as circles
                for landmark in hand_landmarks:
                    x = int(landmark.x * w)
                    y = int(landmark.y * h)
                    cv2.circle(annotated_frame, (x, y), 5, (0, 0, 255), -1)

        return landmarks_list, handedness_list, annotated_frame

    def close(self):
        """Clean up resources."""
        self.landmarker.close()
