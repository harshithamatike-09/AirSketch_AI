
import cv2
import numpy as np


def resize_frame(frame, width=640, height=480):
    """
    Resize webcam frame to the required dimensions.
    """
    return cv2.resize(frame, (width, height))


def convert_to_rgb(frame):
    """
    Convert BGR image into RGB format.
    """
    return cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)


def add_text(frame, text, position=(20, 40),
             color=(255, 255, 255), scale=1,
             thickness=2):
    """
    Display text on an image.
    """
    cv2.putText(
        frame,
        text,
        position,
        cv2.FONT_HERSHEY_SIMPLEX,
        scale,
        color,
        thickness
    )

    return frame


def create_blank_canvas(width=640, height=480):
    """
    Create a blank black canvas.
    """
    return np.zeros(
        (height, width, 3),
        dtype=np.uint8
    )


def blend_images(frame, canvas):
    """
    Combine webcam frame and drawing canvas.
    """
    return cv2.addWeighted(
        frame, 1,
        canvas, 1,
        0
    )


def get_color_code(color_name):
    """
    Return BGR color code.
    """

    colors = {
        "Blue": (255, 0, 0),
        "Red": (0, 0, 255),
        "Green": (0, 255, 0),
        "Yellow": (0, 255, 255),
        "White": (255, 255, 255)
    }

    return colors.get(color_name, (255, 255, 255))
