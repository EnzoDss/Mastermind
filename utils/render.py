from dataclasses import dataclass

import pygame

from utils.choiceBar import ChoiceBar

@dataclass
class Render:
    running: bool = True
    

    def main_loop(self) -> None:
        '''
            Launches the main loop to run the game
        '''

        pygame.init()
        pygame.display.set_caption("Mastermind")
        display = self.display = pygame.display.set_mode((1280, 720))
        clock = pygame.time.Clock()
        cBar = ChoiceBar()

        while self.running:
            self.running = not self.hasQuit()
            display.fill("#2b2b2b")


            # Main game
            cBar.draw(self.display)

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
