from dataclasses import dataclass

import pygame

# import colorpicker
from utils.colors import COLORS


@dataclass
class ChoiceBar():
    # colorPicker: colorpicker.ColorPicker
    display: pygame.Surface
    colors: tuple[str, str, str, str, str, str] = (COLORS["Rouge"], COLORS["Vert"], COLORS["Bleu"], COLORS["Jaune"], COLORS["Magenta"], COLORS["Orange"])
    borders: tuple[int, int, int, int] = (400, 600, 450, 100)
    

    def draw(self):
        pygame.init()
        

        pygame.draw.rect(self.display, "#ffffff", self.borders)

        for i, color in enumerate(self.colors):
            xCenter = self.borders[0] + (i + 1) * self.borders[2] / (len(self.colors) + 1)
            yCenter = self.borders[1] + self.borders[3] / 2
            pygame.draw.circle(self.display, color, (xCenter, yCenter), 25)
