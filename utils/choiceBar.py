from dataclasses import dataclass

import pygame

from utils.colors import COLORS
from utils.colorpicker import ColorPicker


@dataclass
class ChoiceBar():
    display: pygame.Surface
    color_picker: ColorPicker
    colors: tuple[str] = (COLORS["Rouge"], COLORS["Vert"], COLORS["Bleu"], COLORS["Jaune"], COLORS["Magenta"], COLORS["Orange"])
    borders: tuple[int, int, int, int] = (400, 600, 450, 100)
    _clicked: bool = False

    def __init__(self, display):
        self.display = display
        self.color_picker = ColorPicker(self.display)
    

    def draw(self):
        pygame.init()

        pygame.draw.rect(self.display, "#ffffff", self.borders)

        for i, color in enumerate(self.colors):
            xCenter = self.borders[0] + (i + 1) * self.borders[2] / (len(self.colors) + 1)
            yCenter = self.borders[1] + self.borders[3] / 2
            pygame.draw.circle(self.display, color, (xCenter, yCenter), 25)


        if pygame.mouse.get_pressed()[0] and not self._clicked:
            self._clicked = True

            if self.color_picker.visible:
                self.color_picker.close()
            else:
                self.color_picker.open(self.borders[0], self.borders[1])


        if not pygame.mouse.get_pressed()[0]:
            self._clicked = False
        
        
        if self.color_picker.visible:
            self.color_picker.draw()

