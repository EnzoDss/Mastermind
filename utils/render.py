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
        cBar = ChoiceBar()
        button = Button(display, "Valider", (870,625,150,50))

        while self.running:
            self.handle_events(cBar, button)
            display.fill("#2b2b2b")


            # Main game
            button.draw()
            cBar.draw(display)

            pygame.display.flip()
            clock.tick(60)


        pygame.quit()

    def handle_events(self, cBar: ChoiceBar, button:Button) -> None:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if button.is_clicked(event.pos):
                    button.press()
                    cBar.color_picker.close()
                    self.validate(list(cBar.colors[:4]))    
                    pygame.draw.rect(self.display, "white", (40,40,40,40))   
                    print(self.message)    
                    print(cBar.colors[:4])
                    print(self.secret.code)
            

    def validate(self, tentative: list[str]) -> None:
        bien, mal = self.secret.comparer(tentative)
        if self.secret.est_trouve(tentative):
            self.message = "Bravo!"
        else:
            self.message = f"Bien placés : {bien}; mal placés : {mal}"