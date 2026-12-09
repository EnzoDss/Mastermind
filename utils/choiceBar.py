from dataclasses import dataclass

import pygame

from utils.colors import COLORS
from utils.colorpicker import ColorPicker
from utils.colorbtn import ColorBtn


@dataclass
class ChoiceBar():
    colors: tuple[str, str, str, str] = (COLORS["Rouge"], COLORS["Vert"], COLORS["Bleu"], COLORS["Jaune"])
    borders: tuple[int, int, int, int] = (400, 600, 450, 100)
    _clicked: bool = False

    def __init__(self):
        self.color_picker = ColorPicker()
        create_btn = lambda i: ColorBtn(self.colors[i], self.borders[0] + (i + 1) * self.borders[2] / (len(self.colors) + 1),  self.borders[1] + self.borders[3] / 2, 35, self.color_picker, self.borders[3] / 2)
        self.color_btns = [create_btn(i) for i in range(4)]
    

    def draw(self, display: pygame.Surface) -> None:
        '''
            Draws every element of the choice bar

            Args:
                display: Surface to draw into
        '''
        pygame.init()


        pygame.draw.rect(display, "#ffffff", self.borders)
        
        for btn in self.color_btns:
            btn.draw(display)        
        
        self.color_picker.draw(display)

