
class GestureRecognition:

    def __init__(self):
        self.gesture = "Unknown"

    def recognize_gesture(self, landmarks):

        if not landmarks or len(landmarks) < 21:
            self.gesture = "No Hand"
            return self.gesture

        # Get finger tip and joint positions
        thumb_tip = landmarks[4]
        index_tip = landmarks[8]
        middle_tip = landmarks[12]
        ring_tip = landmarks[16]
        pinky_tip = landmarks[20]

        index_pip = landmarks[6]
        middle_pip = landmarks[10]
        ring_pip = landmarks[14]
        pinky_pip = landmarks[18]

        # Check which fingers are raised
        index_up = index_tip[2] < index_pip[2]
        middle_up = middle_tip[2] < middle_pip[2]
        ring_up = ring_tip[2] < ring_pip[2]
        pinky_up = pinky_tip[2] < pinky_pip[2]

        # Identify gestures
        if index_up and not middle_up and not ring_up and not pinky_up:
            self.gesture = "DRAW"

        elif index_up and middle_up and not ring_up and not pinky_up:
            self.gesture = "MOVE"

        elif index_up and middle_up and ring_up and pinky_up:
            self.gesture = "CLEAR"

        elif not index_up and not middle_up and not ring_up and not pinky_up:
            self.gesture = "STOP"

        else:
            self.gesture = "UNKNOWN"

        return self.gesture
