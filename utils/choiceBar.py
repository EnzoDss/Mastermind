from dataclasses import dataclass

import pygame

# import colorpicker


@dataclass
class ChoiceBar(pygame.sprite.Sprite):
    # colors: list[tuple[int, int, int]]
    # colorPicker: colorpicker.ColorPicker
    display: pygame.Surface
    

    def draw(self):
        pygame.init()
        borders = {"origin":(50, 50), "size":(100, 30)}
        

        pygame.draw.rect(self.display, "#ffffff", pygame.Rect(borders["origin"], borders["size"], width=2))
