import pygame

from utils.choiceBar import ChoiceBar
from utils.guess import Guess

class GuessLog:
    def __init__(self):
        self.guesses = []
        self.borders = (400, 30, 400, 500)
        self.scroll_sensitivity = 20

    def scroll(self, offset) -> None:
        delta_y = 0

        if len(self.guesses) > 0:
            if offset > 0:
                dist = self.borders[1] - self.guesses[0].borders[1]
                if dist + offset * self.scroll_sensitivity >= 0:
                    delta_y = offset * self.scroll_sensitivity
            
            if offset < 0:
                dist = (self.borders[1] + self.borders[3]) - (self.guesses[-1].borders[1] + self.guesses[0].borders[3])
                if dist - offset * self.scroll_sensitivity <= 0:
                    delta_y = offset * self.scroll_sensitivity

        for guess in self.guesses:
            guess.borders = (guess.borders[0], guess.borders[1] + delta_y, guess.borders[2], guess.borders[3])

    def collides(self, x, y):
        return pygame.Rect(*self.borders).collidepoint(x, y)

    def draw(self, display: pygame.Surface) -> None:
        display.set_clip(pygame.Rect(*self.borders))

        for guess in self.guesses:
            guess.draw(display)

        display.set_clip(None)
        # Debug collisions
        # pygame.draw.rect(display, "#ff0000", self.borders, width=2)
    

    def append(self, choice_bar: ChoiceBar, w_placed: int, g_col: int) -> None:
        for guess in self.guesses:
            guess.borders = (guess.borders[0], guess.borders[1] - guess.borders[3] - 10, guess.borders[2], guess.borders[3])

        colors = [btn.color for btn in choice_bar.color_btns]
        new_guess = Guess(colors, well_placed=w_placed, good_col=g_col)

        if len(self.guesses) > 0:
            new_guess.borders = (self.guesses[-1].borders[0], self.guesses[-1].borders[1] + self.guesses[-1].borders[3] + 10, self.guesses[-1].borders[2], self.guesses[-1].borders[3])
        
        self.guesses.append(new_guess)

        