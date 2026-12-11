from dataclasses import dataclass

import pygame
from pathlib import Path
from utils.colors import COLORS
from utils.colorpicker import ColorPicker
from utils.colorbtn import ColorBtn


ROOT = Path(__file__).resolve().parent.parent 
BG_PATH = ROOT / "Images" / "colorpicker.jpg"

@dataclass
class ChoiceBar():
    base_colors: tuple[str, str, str, str] = (COLORS["Rouge"], COLORS["Vert"], COLORS["Bleu"], COLORS["Jaune"])
    borders: tuple[int, int, int, int] = (400, 600, 450, 100)
    _clicked: bool = False

    def __init__(self):
        self.color_picker = ColorPicker()
        self.color_btns = []

        bg = pygame.image.load(BG_PATH).convert()
        self.bg = pygame.transform.smoothscale(bg, (self.borders[2], self.borders[3]))
        
        for i in range(4):
            color = self.borders[0] + (i + 1) * self.borders[2] / (len(self.base_colors) + 1)
            x = self.borders[1] + self.borders[3] / 2
            self.color_btns.append(ColorBtn(self.base_colors[i], color, x, 35, self.color_picker, self.borders[3] / 2))


    def update(self) -> None:
        '''
            Update child elements
        '''
        for btn in self.color_btns:
            btn.update()

        self.color_picker.update()
    

    def draw(self, display: pygame.Surface) -> None:
        '''
            Draws every element of the choice bar

            Args:
                display: Surface to draw into
        '''
        pygame.init()

        display.blit(self.bg, (self.borders[:2]))
        pygame.draw.rect(display, "#ffffff", self.borders, width=3)
        
        for btn in self.color_btns:
            btn.draw(display)        
        
        self.color_picker.draw(display)

