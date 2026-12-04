from dataclasses import dataclass

import pygame

from utils.choiceBar import ChoiceBar
from utils.button import Button
from utils.secretcode import SecretCode

@dataclass
class Render:
    secret: SecretCode
    running: bool = True
    message: str = ""

    def main_loop(self) -> None:
        '''
            Launches the main loop to run the game
        '''

        pygame.init()
        pygame.display.set_caption("Mastermind")
        display = self.display = pygame.display.set_mode((1280, 720))
        clock = pygame.time.Clock()
        cBar = ChoiceBar(display)
        button = Button(display, "Valider", (870,625,150,50))

        while self.running:
            self.running = not self.hasQuit()
            display.fill("#2b2b2b")


            # Main game
            button.draw()
            cBar.draw()

            pygame.display.flip()
            clock.tick(60)


        pygame.quit()

    def hasQuit(self) -> bool:
        '''
            Has the application been quitted either by the 'X' button or in another way
        '''

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return True
        return False

    def validate(self, tentative: list[str]) -> None:
        bien, mal = self.secret.comparer(tentative)
        if self.secret.est_trouve(tentative):
            self.message = "Bravo!"
        else:
            self.message = f"Bien placés : {bien}; mal placés : {mal}"