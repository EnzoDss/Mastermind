from dataclasses import dataclass

import pygame
from pathlib import Path
from utils.choiceBar import ChoiceBar
from utils.button import Button
from utils.secretcode import SecretCode
from utils.guesslog import GuessLog

@dataclass
class Render:
    secret: SecretCode
    running: bool = True
    win: bool = False
    lose: bool = False
    debug: bool = True
    message: str = ""
    turn: int = 0


    def main_loop(self) -> None:
        '''
            Launches the main loop to run the game
        '''
        ROOT = Path(__file__).resolve().parent.parent 
        BG_PATH = ROOT / "Images" / "Mastermind_bg.jpg"
        pygame.init()
        pygame.display.set_caption("Mastermind")
        self.display = pygame.display.set_mode((1280, 720))
        
        clock = pygame.time.Clock()
        self.choice_bar = ChoiceBar()
        self.guess_log = GuessLog()
        button = Button(self.display, "Valider", (870,625,150,50))

        while self.running:
            self.handle_events(self.choice_bar, button)
            # self.display.fill("#2b2b2b")
            bg = pygame.image.load(BG_PATH).convert()
            bg = pygame.transform.smoothscale(bg, (1280, 720))
            self.display.blit(bg, (0, 0))

            # Main game
            if not self.win and not self.lose:
                self.choice_bar.update()
                button.draw()

            self.guess_log.draw(self.display)
            self.choice_bar.draw(self.display)

            if self.message and self.win or self.lose:
                font = pygame.font.SysFont("Arial", 100)
                self.display.blit(font.render(self.message, True, "#ffffff"), (640 - font.size(self.message)[0] / 2, 360 - font.size(self.message)[1] / 2))


            pygame.display.flip()
            clock.tick(60)


        pygame.quit()

    def handle_events(self, cBar: ChoiceBar, button:Button) -> None:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if button.is_clicked(event.pos) and not (self.win or self.lose):
                    button.press()
                    cBar.color_picker.close()

                    tentative = [btn.color for btn in cBar.color_btns[:4]]
                    self.validate(tentative)
                    
                    pygame.draw.rect(self.display, "white", (40,40,40,40))

                    if self.debug:
                        print(self.message)    
                        print(f"Guess : {tentative}")
                        print(f"Code : {self.secret.code}")
            
            if event.type == pygame.MOUSEWHEEL:
                if self.guess_log.collides(*pygame.mouse.get_pos()):
                    self.guess_log.scroll(event.y)

            

    def validate(self, tentative: list[str]) -> None:
        bien, mal = self.secret.comparer(tentative)
        if self.secret.est_trouve(tentative):
            self.message = "Bravo !"
            self.win = True
        else:
            self.message = f"Bien placés : {bien}; mal placés : {mal}"

        self.turn += 1

        if self.turn >= 10 and not self.win:
            self.lose = True
            self.message = "Perdu !"

        self.guess_log.append(self.choice_bar, bien, mal)
        