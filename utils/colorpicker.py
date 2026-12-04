from dataclasses import dataclass

import pygame
from utils.colors import COLORS


@dataclass
class ColorPicker:
    display: pygame.Surface
    COLORS: list[str]
    borders: tuple[int, int, int, int] = (400, 600, 250, 200)
    visible = False

    def __init__(self, display):
        self.display = display
        self.COLORS = [col for col in COLORS.values()]

    def open(self, x, y):
        self.borders = x, y - self.borders[3] - 10, self.borders[2], self.borders[3]
        self.visible = True

    def close(self):
        self.visible = False

    def draw(self):
        if self.visible:
            pygame.draw.rect(self.display, "#88888888", self.borders)

            for i, color in enumerate(self.COLORS):
                xCenter = self.borders[0] + (i % 3 + 1) * self.borders[2] / (len(self.COLORS) / 2 + 1)
                yCenter = self.borders[1] + (1 + i // 3) * self.borders[3] / 3
                pygame.draw.circle(self.display, color, (xCenter, yCenter), 25)