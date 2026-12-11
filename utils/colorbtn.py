import math

import pygame

class ColorBtn:
    def __init__(self, color: str, x: int, y: int, r: int, color_picker, deltaY):
        self.color = color

        red = int(color[1:3], 16)
        green = int(color[3:5], 16)
        blue = int(color[5:], 16)

        self.init_dark_col(red, green, blue)
        
        # self.light_color = 
        self.pos = (x, y)
        self.r = r

        self.color_picker = color_picker
        self.deltaY = deltaY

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

    def open_color_picker(self) -> None:
        '''
            Open or closes the color picker depending to its visibility
        '''

        if self.color_picker.visible:
            self.color_picker.close()
        else:
            self.color_picker.open(self.pos[0] - self.color_picker.borders[2] / 2, self.pos[1] - self.deltaY, self)



    def update(self) -> None:
        '''
            Clicked events
        '''
        
        if pygame.mouse.get_pressed()[0] and not self.clicked and not self.clicked_out:
            if math.dist(pygame.mouse.get_pos(), self.pos) <= self.r:
                self.clicked = True
                self.open_color_picker()
            else:
                self.clicked_out = True

        if not pygame.mouse.get_pressed()[0]:
            self.clicked = False
            self.clicked_out = False

    def draw(self, display: pygame.Surface) -> None:
        '''
            Draws the button

            Args:
                display: Surface to draw into
        '''

        if self.clicked and not self.clicked_out:
            pygame.draw.circle(display, self.dark_color, self.pos, self.r)
        else:
            pygame.draw.circle(display, self.color, self.pos, self.r)

        
        
