
import cv2
import numpy as np


class DrawingCanvas:

    def __init__(self, width=640, height=480):

        self.width = width
        self.height = height

        # Create a black drawing canvas
        self.canvas = np.zeros(
            (height, width, 3),
            dtype=np.uint8
        )

        self.previous_x = 0
        self.previous_y = 0

        # Default drawing color (Blue)
        self.color = (255, 0, 0)

        # Drawing thickness
        self.thickness = 8

    def set_color(self, color):

        colors = {
            "Blue": (255, 0, 0),
            "Red": (0, 0, 255),
            "Green": (0, 255, 0),
            "Yellow": (0, 255, 255),
            "White": (255, 255, 255)
        }

        if color in colors:
            self.color = colors[color]

    def draw(self, x, y, gesture="DRAW"):

        if gesture == "DRAW":

            if self.previous_x == 0 and self.previous_y == 0:
                self.previous_x = x
                self.previous_y = y

            cv2.line(
                self.canvas,
                (self.previous_x, self.previous_y),
                (x, y),
                self.color,
                self.thickness
            )

            self.previous_x = x
            self.previous_y = y

        else:
            self.previous_x = 0
            self.previous_y = 0

    def clear_canvas(self):

        self.canvas = np.zeros(
            (self.height, self.width, 3),
            dtype=np.uint8
        )

        self.previous_x = 0
        self.previous_y = 0

    def erase(self, x, y, radius=25):

        cv2.circle(
            self.canvas,
            (x, y),
            radius,
            (0, 0, 0),
            -1
        )

        self.previous_x = 0
        self.previous_y = 0

    def get_canvas(self):

        return self.canvas.copy()
