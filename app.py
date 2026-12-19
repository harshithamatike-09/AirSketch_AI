
import streamlit as st
import cv2
import mediapipe as mp
import numpy as np
from PIL import Image
import time

st.set_page_config(
    page_title="AirSketch AI",
    page_icon="🎨",
    layout="wide"
)

st.title("🎨 AirSketch AI")
st.subheader("Real-Time Hand Gesture Drawing and Recognition")

st.write("Draw in the air using your index finger!")

# Drawing tools
st.sidebar.title("Drawing Tools")

color = st.sidebar.selectbox(
    "Select Drawing Color",
    ["Blue", "Red", "Green", "Yellow", "White"]
)

colors = {
    "Blue": (255, 0, 0),
    "Red": (0, 0, 255),
    "Green": (0, 255, 0),
    "Yellow": (0, 255, 255),
    "White": (255, 255, 255)
}

brush_size = st.sidebar.slider(
    "Brush Size", 2, 20, 5
)

eraser = st.sidebar.checkbox("Eraser")
clear = st.sidebar.button("Clear Canvas")

# Session state
if "canvas" not in st.session_state:
    st.session_state.canvas = None

if "previous_point" not in st.session_state:
    st.session_state.previous_point = None

if clear:
    st.session_state.canvas = None
    st.session_state.previous_point = None

# Camera controls
start = st.sidebar.button("Start Camera")
stop = st.sidebar.button("Stop Camera")

# MediaPipe setup
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

camera_area = st.empty()
canvas_area = st.empty()
status_area = st.empty()

if start:
    st.session_state.running = True

if stop:
    st.session_state.running = False
    st.session_state.previous_point = None

if "running" not in st.session_state:
    st.session_state.running = False

if st.session_state.running:

    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        st.error("Camera not found. Please check webcam connection.")
        st.session_state.running = False

    else:
        with mp_hands.Hands(
            max_num_hands=1,
            min_detection_confidence=0.7,
            min_tracking_confidence=0.7
        ) as hands:

            while st.session_state.running:

                ret, frame = cap.read()

                if not ret:
                    st.error("Unable to read camera.")
                    break

                frame = cv2.flip(frame, 1)

                h, w, _ = frame.shape

                if st.session_state.canvas is None:
                    st.session_state.canvas = np.zeros(
                        (h, w, 3), dtype=np.uint8
                    )

                rgb = cv2.cvtColor(
                    frame, cv2.COLOR_BGR2RGB
                )

                results = hands.process(rgb)

                if results.multi_hand_landmarks:

                    for hand_landmarks in results.multi_hand_landmarks:

                        mp_draw.draw_landmarks(
                            frame,
                            hand_landmarks,
                            mp_hands.HAND_CONNECTIONS
                        )

                        index = hand_landmarks.landmark[8]
                        middle = hand_landmarks.landmark[12]

                        ix = int(index.x * w)
                        iy = int(index.y * h)

                        mx = int(middle.x * w)
                        my = int(middle.y * h)

                        # Index finger up, middle finger down
                        if index.y < hand_landmarks.landmark[6].y:
                            current_point = (ix, iy)

                            if eraser:
                                cv2.circle(
                                    st.session_state.canvas,
                                    current_point,
                                    brush_size * 3,
                                    (0, 0, 0),
                                    -1
                                )

                            elif st.session_state.previous_point:
                                cv2.line(
                                    st.session_state.canvas,
                                    st.session_state.previous_point,
                                    current_point,
                                    colors[color],
                                    brush_size
                                )

                            st.session_state.previous_point = current_point

                        else:
                            st.session_state.previous_point = None

                        cv2.circle(
                            frame, (ix, iy), 8, (0, 255, 0), -1
                        )

                else:
                    st.session_state.previous_point = None

                combined = cv2.addWeighted(
                    frame, 0.5,
                    st.session_state.canvas, 0.5,
                    0
                )

                camera_area.image(
                    cv2.cvtColor(combined, cv2.COLOR_BGR2RGB),
                    channels="RGB"
                )

                status_area.success(
                    "Hand detected!" if results.multi_hand_landmarks
                    else "Show your hand to the camera."
                )

                time.sleep(0.03)

        cap.release()

else:
    st.info("Click Start Camera in the sidebar to begin.")

    if st.session_state.canvas is not None:
        canvas_area.image(
            cv2.cvtColor(
                st.session_state.canvas,
                cv2.COLOR_BGR2RGB
            )
        )
