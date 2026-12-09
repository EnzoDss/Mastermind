import pygame

class Guess:
    def __init__ (self, colors: list[str], x = 400, y = 450, width = 400, height = 85, *, well_placed: int, good_col: int):
        self.colors = colors
        self.borders = (x, y, width, height)

        self.well_placed = well_placed
        self.good_col = good_col

    def draw(self, display: pygame.Surface) -> None:
        pygame.draw.rect(display, "#bbbbbb", self.borders)

        for i, col in enumerate(self.colors):
            xCenter = self.borders[0] + (i + 1) * self.borders[2] / (len(self.colors) + 1)
            yCenter = self.borders[1] + self.borders[3] / 2 - 10
            pygame.draw.circle(display, col, (xCenter, yCenter), 20)

        font = pygame.font.SysFont("Arial", 20)
        xText = self.borders[0] + self.borders[2] + 10
        yText = self.borders[1] + self.borders[3] / 3
        display.blit(font.render(str(self.well_placed), True, "#ff0000"), (xText, yText))

        xText = self.borders[0] + self.borders[2] + 10
        yText = self.borders[1] + 2 * self.borders[3] / 3 - 10
        display.blit(font.render(str(self.good_col), True, "#ffff00"), (xText, yText))
