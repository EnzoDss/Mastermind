from dataclasses import dataclass

import pygame
from pathlib import Path
from utils.choiceBar import ChoiceBar
from utils.button import Button
from utils.secretcode import SecretCode
from utils.guesslog import GuessLog
from utils.uihandler import UIHandler
from utils.uihandler import UIAnchors
from utils.endbox import Endbox

ROOT = Path(__file__).resolve().parent.parent 
BG_PATH = ROOT / "Images" / "Mastermind_bg.jpg"



@dataclass
class Render:
    secret: SecretCode
    running: bool = True
    win: bool = False
    lose: bool = False
    debug: bool = True
    message: str = ""
    turn: int = 0
    show_board: bool = False


    def main_loop(self) -> None:
        '''
            Launches the main loop to run the game
        '''
        
        pygame.init()
        pygame.display.set_caption("Mastermind")
        self.display = pygame.display.set_mode((1280, 720))
        bg = pygame.image.load(BG_PATH).convert()
        bg = pygame.transform.smoothscale(bg, (1280, 720))
        
        clock = pygame.time.Clock()
        self.choice_bar = ChoiceBar()
        self.guess_log = GuessLog()
        self.validate_btn = Button(self.display, "Valider", (870, 625, 150, 50))
        self.end_box = Endbox(self.display)
        self.back_btn = Button(self.display, "Retour", (870, 625, 150, 50))
        # Exemple utilisation pour Bouton
        # bt = Button(self.display, "Test", UIHandler.snap_at((150, 50), UIAnchors().CENTER_CENTER) + (150, 50))
        
        while self.running:
            self.handle_events(self.choice_bar, self.validate_btn)
            
            self.display.blit(bg, (0, 0))
            game_over = self.win or self.lose

            # Main game
            if not game_over:
                self.choice_bar.update()
                self.validate_btn.draw()

            self.guess_log.draw(self.display)
            self.choice_bar.draw(self.display)

            if game_over:
                if self.show_board:
                    self.back_btn.draw()
                else:
                    self.display.blit(self.blur(self.display.get_size()[0], self.display.get_size()[1]))
                    self.end_box.draw_end_box(self.display, self.message)

            pygame.display.flip()
            clock.tick(60)

        pygame.quit()

    def blur(self, w, h):
        blur_overlay = pygame.transform.smoothscale(
            pygame.transform.smoothscale(
                self.display,
                (int(w * 0.1), int(h * 0.1))
            ),
            (w, h)
        )
        for _ in range(5):
            blur_overlay = pygame.transform.smoothscale(
                pygame.transform.smoothscale(
                    blur_overlay,
                    (int(w * 0.1), int(h * 0.1))
                ),
                (w, h)
            )
        return blur_overlay


    def handle_events(self, cBar: ChoiceBar, button:Button) -> None:
        game_over = self.win or self.lose
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                
                if button.is_clicked(event.pos) and not game_over:
                    button.press()
                    cBar.color_picker.close()

                    tentative = [btn.color for btn in cBar.color_btns[:4]]
                    self.validate(tentative)
                    
                    pygame.draw.rect(self.display, "white", (40,40,40,40))

                    if self.debug:
                        print(self.message)    
                        print(f"Guess : {tentative}")
                        print(f"Code : {self.secret.code}")
                elif game_over:
                    if self.show_board:
                        if self.back_btn.is_clicked(event.pos):
                            self.back_btn.press()
                            self.show_board = False
                    else:
                        if self.end_box.replay_btn.is_clicked(event.pos):
                            self.end_box.replay_btn.press()
                            self.reset()
                        elif self.end_box.view_btn.is_clicked(event.pos):
                            self.end_box.view_btn.press()
                            self.show_board = True

            
            if event.type == pygame.MOUSEWHEEL and not game_over :
                if self.guess_log.collides(*pygame.mouse.get_pos()):
                    self.guess_log.scroll(event.y)
            elif event.type == pygame.MOUSEWHEEL and self.show_board:
                if self.guess_log.collides(*pygame.mouse.get_pos()):
                    self.guess_log.scroll(event.y)


            

    def validate(self, tentative: list[str]) -> None:
        bien, mal = self.secret.comparer(tentative)
        if self.secret.est_trouve(tentative):
            self.message = "You Win!"
            self.win = True
        
        self.turn += 1
        if self.turn >= 10 and not self.win:
            self.lose = True
            self.message = "You Lose!"

        self.guess_log.append(self.choice_bar, bien, mal)

    def reset(self):
        """start new game"""
        self.secret = SecretCode(self.secret.nb_pions)
        self.choice_bar = ChoiceBar()
        self.guess_log = GuessLog()
        self.win = False
        self.lose = False
        self.message = ""
        self.turn = 0
        self.show_board = False
        if self.debug:
            print(f"Nouvau code : {self.secret.code}")

    

        