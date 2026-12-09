from dataclasses import dataclass

import pygame
from utils.colors import COLORS
from utils.selectionbtn import SelectionBtn
from utils.colorbtn import ColorBtn


@dataclass
class ColorPicker:
    display: pygame.Surface
    selection_btns: list[SelectionBtn]
    borders: tuple[int, int, int, int] = (400, 600, 250, 200)
    visible = False

    def __init__(self):
        create_btns = lambda i, col: SelectionBtn(col, self.borders[0] + (i % 3 + 1) * self.borders[2] / (len(COLORS) / 2 + 1), self.borders[1] + (1 + i // 3) * self.borders[3] / 3, 25)
        self.selection_btns = [create_btns(i, col) for i, col in enumerate(COLORS.values())]

    def open(self, x: int, y: int, target: ColorBtn) -> None:
        '''
            Opens the color picker at the right position

            Args:
                x: x coordinate of the target
                y: y coordinate of the target
                target: ColorBtn targeted by the color change
        '''
        self.borders = x, y - self.borders[3] - 10, self.borders[2], self.borders[3]

        for i, btn in enumerate(self.selection_btns):
            xCenter = self.borders[0] + (i % 3 + 1) * self.borders[2] / (len(COLORS) / 2 + 1)
            yCenter = self.borders[1] + (1 + i // 3) * self.borders[3] / 3
            btn.pos = xCenter, yCenter
            btn.target = target

        self.visible = True

    def close(self) -> None:
        '''
            Closes the color picker
        '''

        self.visible = False

    def draw(self, display) -> None:
        '''
            Draws every button of the color picker

            Args:
                display: Surface to draw into
        '''

        if self.visible:
            pygame.draw.rect(display, "#88888888", self.borders)

            for btn in self.selection_btns:
                btn.draw(display)
