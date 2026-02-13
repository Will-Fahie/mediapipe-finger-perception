import cv2
from src.camera import CameraCapture
from src.hand_detector import HandDetector
from src.finger_counter import FingerCounter
from config import WINDOW_NAME, FONT, FONT_SCALE, FONT_COLOR, FONT_THICKNESS


def main():
    """Main application loop."""
    # Initialize components
    camera = CameraCapture()
    hand_detector = HandDetector()
    finger_counter = FingerCounter()

    try:
        # Initialize camera
        camera.initialize()
        print("Camera initialized successfully!")
        print("Press 'q' or ESC to exit")

        while True:
            # Capture frame
            frame = camera.read_frame()

            if frame is None:
                print("Failed to capture frame")
                break

            # Detect hands
            landmarks_list, handedness_list, annotated_frame = hand_detector.detect(frame)

            # Count fingers if hand detected
            if landmarks_list:
                total_fingers = 0
                hand_counts = []

                # Process each detected hand
                for landmarks, handedness in zip(landmarks_list, handedness_list):
                    # Count fingers for this hand
                    finger_count = finger_counter.count_fingers(landmarks, handedness)
                    total_fingers += finger_count
                    hand_counts.append((handedness, finger_count))

                # Display total finger count
                text = f"Total Fingers: {total_fingers}"
                cv2.putText(
                    annotated_frame,
                    text,
                    (10, 70),
                    FONT,
                    FONT_SCALE,
                    FONT_COLOR,
                    FONT_THICKNESS
                )

                # Display individual hand counts below
                y_offset = 140
                for handedness, count in hand_counts:
                    hand_text = f"{handedness}: {count}"
                    cv2.putText(
                        annotated_frame,
                        hand_text,
                        (10, y_offset),
                        FONT,
                        1,
                        (255, 255, 0),  # Cyan
                        2
                    )
                    y_offset += 50
            else:
                # No hand detected
                cv2.putText(
                    annotated_frame,
                    "No hand detected",
                    (10, 70),
                    FONT,
                    1,
                    (0, 0, 255),  # Red
                    2
                )

            # Display frame
            cv2.imshow(WINDOW_NAME, annotated_frame)

            # Check for exit key
            key = cv2.waitKey(1) & 0xFF
            if key == ord('q') or key == 27:  # 'q' or ESC
                break

    except RuntimeError as e:
        print(f"Error: {e}")
    except KeyboardInterrupt:
        print("\nApplication interrupted by user")
    finally:
        # Clean up
        camera.release()
        hand_detector.close()
        cv2.destroyAllWindows()
        print("Application closed successfully")


if __name__ == "__main__":
    main()
