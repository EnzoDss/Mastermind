import math

import pygame

class SelectionBtn:
    def __init__(self, color, x, y, r):
        self.color = color
        self.pos = (x, y)
        self.r = r

        self.target = None

        self.clicked = False

        

    def change_color(self):
        if self.target is not None:
            self.target.color = self.color


    def draw(self, display):
        pygame.draw.circle(display, self.color, self.pos, self.r)

        
        if pygame.mouse.get_pressed()[0] and not self.clicked:
            if math.dist(pygame.mouse.get_pos(), self.pos) <= self.r:
                self.clicked = True
                self.change_color()

        if not pygame.mouse.get_pressed()[0]:
            self.clicked = False
