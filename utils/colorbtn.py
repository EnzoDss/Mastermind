import math

import pygame

class ColorBtn:
    def __init__(self, color, x, y, r, color_picker, deltaY):
        self.color = color
        self.pos = (x, y)
        self.r = r

        self.color_picker = color_picker
        self.deltaY = deltaY

        self.clicked = False

        

    def open_color_picker(self) -> None:
        '''
            Open or closes the color picker depending to its visibility
        '''

        if self.color_picker.visible:
            self.color_picker.close()
        else:
            self.color_picker.open(self.pos[0] - self.color_picker.borders[2] / 2, self.pos[1] - self.deltaY, self)


    def draw(self, display: pygame.Surface) -> None:
        '''
            Draws the button and acts if clicked

            Args:
                display: Surface to draw into
        '''

        pygame.draw.circle(display, self.color, self.pos, self.r)

        
        if pygame.mouse.get_pressed()[0] and not self.clicked:
            if math.dist(pygame.mouse.get_pos(), self.pos) <= self.r:
                self.clicked = True
                self.open_color_picker()

        if not pygame.mouse.get_pressed()[0]:
            self.clicked = False
