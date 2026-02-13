class FingerCounter:
    """Counts extended fingers from hand landmarks."""

    # Landmark indices for finger tips and joints
    THUMB_TIP = 4
    THUMB_IP = 3

    INDEX_TIP = 8
    INDEX_PIP = 6

    MIDDLE_TIP = 12
    MIDDLE_PIP = 10

    RING_TIP = 16
    RING_PIP = 14

    PINKY_TIP = 20
    PINKY_PIP = 18

    def count_fingers(self, landmarks, handedness):
        """
        Count the number of extended fingers.

        Args:
            landmarks: MediaPipe hand landmarks
            handedness: "Left" or "Right"

        Returns:
            int: Number of extended fingers (0-5)
        """
        fingers_up = []

        # Thumb - special case (horizontal check)
        thumb_tip = landmarks.landmark[self.THUMB_TIP]
        thumb_ip = landmarks.landmark[self.THUMB_IP]

        if handedness == "Right":
            # For right hand, thumb extended if tip is left of IP joint
            if thumb_tip.x < thumb_ip.x:
                fingers_up.append(1)
            else:
                fingers_up.append(0)
        else:
            # For left hand, thumb extended if tip is right of IP joint
            if thumb_tip.x > thumb_ip.x:
                fingers_up.append(1)
            else:
                fingers_up.append(0)

        # Other four fingers - check if tip is above PIP joint
        finger_tips = [self.INDEX_TIP, self.MIDDLE_TIP, self.RING_TIP, self.PINKY_TIP]
        finger_pips = [self.INDEX_PIP, self.MIDDLE_PIP, self.RING_PIP, self.PINKY_PIP]

        for tip_id, pip_id in zip(finger_tips, finger_pips):
            tip = landmarks.landmark[tip_id]
            pip = landmarks.landmark[pip_id]

            # Finger is up if tip is above (lower y value) than PIP
            if tip.y < pip.y:
                fingers_up.append(1)
            else:
                fingers_up.append(0)

        # Return total count
        return sum(fingers_up)
