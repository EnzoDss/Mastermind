from dataclasses import dataclass

import pygame

# import colorpicker
from utils.colors import COLORS


@dataclass
class ChoiceBar():
    # colorPicker: colorpicker.ColorPicker
    display: pygame.Surface
    colors: tuple[str] = (COLORS["Rouge"], COLORS["Rouge"], COLORS["Rouge"], COLORS["Rouge"])
    borders: tuple[int, int, int, int] = (50, 50, 100, 30)
    

    def draw(self):
        pygame.init()
        

        pygame.draw.rect(self.display, "#ffffff", self.borders)

        for i, color in enumerate(self.colors):
            pygame.draw.circle(self.display, color, (10 + self.borders[0] + i * 25, self.borders[1] + 15), 5)
