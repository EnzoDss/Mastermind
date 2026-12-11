from dataclasses import dataclass
from pathlib import Path
import pygame
from utils.colors import COLORS
from utils.selectionbtn import SelectionBtn
from utils.colorbtn import ColorBtn

ROOT = Path(__file__).resolve().parent.parent 
BG_PATH = ROOT / "Images" / "colorpicker.jpg"

@dataclass
class ColorPicker:
    display: pygame.Surface
    selection_btns: list[SelectionBtn]
    borders: tuple[int, int, int, int] = (400, 600, 250, 200)
    visible: bool = False
    clicked: bool = True

    def __init__(self):
        create_btns = lambda i, col: SelectionBtn(col, self.borders[0] + (i % 3 + 1) * self.borders[2] / (len(COLORS) / 2 + 1), self.borders[1] + (1 + i // 3) * self.borders[3] / 3, 25)
        self.selection_btns = [create_btns(i, col) for i, col in enumerate(COLORS.values())]
        bg = pygame.image.load(BG_PATH).convert()
        self.bg = pygame.transform.smoothscale(bg, (self.borders[2], self.borders[3]))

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
        self.clicked = True

    def close(self) -> None:
        '''
            Closes the color picker
        '''

        self.visible = False


    def update(self) -> None:
        '''
            If active updates child elements and handle clicked events
        '''

        if self.visible:
            for btn in self.selection_btns:
                btn.update()

            if pygame.mouse.get_pressed()[0] and not self.clicked:
                if not pygame.Rect(*self.borders).collidepoint(pygame.mouse.get_pos()):
                    self.close()

            if not pygame.mouse.get_pressed()[0]:
                self.clicked = False


    def draw(self, display) -> None:
        '''
            Draws every button of the color picker

            Args:
                display: Surface to draw into
        '''

        if self.visible:
            display.blit(self.bg, self.borders[:2])
            pygame.draw.rect(display, "#88888888", self.borders, width = 3)

            for btn in self.selection_btns:
                btn.draw(display)
