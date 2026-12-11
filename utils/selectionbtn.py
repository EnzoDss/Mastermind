import math

import pygame

class SelectionBtn:
    def __init__(self, color, x, y, r):
        self.color = color

        red = int(color[1:3], 16)
        green = int(color[3:5], 16)
        blue = int(color[5:], 16)

        self.init_dark_col(red, green, blue)


        self.pos = (x, y)
        self.r = r

        self.target = None

        self.clicked = False
        self.clicked_out = False



    def init_dark_col(self, red: int, green: int, blue: int) -> None:
        '''
            Initializes a darken color of the base one

            Args:
                red: red value in int
                gree: green value in int
                blue: blue value in int
        '''
        dark_mult = 0.5

        dark_red_hex = int(red * dark_mult)
        dark_green_hex = int(green * dark_mult)
        dark_blue_hex = int(blue * dark_mult)

        self.dark_color = f"#{dark_red_hex:02x}{dark_green_hex:02x}{dark_blue_hex:02x}".upper()
        

    def change_color(self) -> None:
        '''
            Changes guess color
        '''
        if self.target is not None:
            self.target.color = self.color
            self.target.dark_color = self.dark_color



    def update(self):
        '''
            Clicked events
        '''
        
        if pygame.mouse.get_pressed()[0] and not self.clicked and not self.clicked_out:
            if math.dist(pygame.mouse.get_pos(), self.pos) <= self.r:
                self.clicked = True
                self.change_color()
            else:
                self.clicked_out = True

        if not pygame.mouse.get_pressed()[0]:
            self.clicked = False
            self.clicked_out = False

    def draw(self, display):
        if self.clicked and not self.clicked_out:
            pygame.draw.circle(display, self.dark_color, self.pos, self.r)
        else:
            pygame.draw.circle(display, self.color, self.pos, self.r)
