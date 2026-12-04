import pygame
 
 
class Button:
    '''
        Bouton rectangulaire cliquable avec un texte
    '''
    PRESS_DURATION = 150
    DEPTH = 6
 
    def __init__(self, display: pygame.Surface, text: str, rect: tuple[int, int, int, int]):
        self.display = display
        self.text = text
        self.rect = pygame.Rect(rect)
        self.font = pygame.font.SysFont(None, 36)
        self.pressed_at: int | None = None

    def press(self) -> None:
        """Animation de pressage"""
        self.pressed_at = pygame.time.get_ticks()

    def is_pressed(self) -> bool:
        if self.pressed_at is None:
            return False
        return pygame.time.get_ticks() - self.pressed_at < self.PRESS_DURATION
 
    def is_clicked(self, pos: tuple[int, int]) -> bool:
        return self.rect.collidepoint(pos)
 
    def draw(self) -> None:
        pressed = self.is_pressed()
        face = self.rect.move(0, self.DEPTH if pressed else 0)
        color = "#243819" if pressed else "#3e9e21"
        pygame.draw.rect(self.display, "#3e9e21", self.rect.move(0, self.DEPTH), border_radius=8)
        pygame.draw.rect(self.display, color, face, border_radius=8)
        label = self.font.render(self.text, True, "#000000")
        self.display.blit(label, label.get_rect(center=self.rect.center))