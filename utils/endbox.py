import pygame
from utils.button import Button


class Endbox:
    def __init__(self, display: pygame.Surface):
        
        self.end_box = pygame.Rect(0, 0, 500, 300)
        self.end_box.center = display.get_rect().center
        self.end_font = pygame.font.Font(None, 100)

        y = self.end_box.bottom - 80
        self.replay_btn = Button(display, "Play again", (self.end_box.centerx - 185, y, 150, 50))
        self.view_btn = Button(display,"Rewatch", (self.end_box.centerx - 15, y, 200, 50))        
        

    def draw_end_box(self, display: pygame.Surface, message):
            overlay = pygame.Surface(display.get_size(), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 60))
            display.blit(overlay, (0,0))
    
            box_surf = pygame.Surface(self.end_box.size, pygame.SRCALPHA)
            pygame.draw.rect(box_surf, (240, 230, 210, 230), box_surf.get_rect(), border_radius=20)
            pygame.draw.rect(box_surf, "#710000", box_surf.get_rect(), width=4, border_radius=20)
            display.blit(box_surf, self.end_box.topleft)
    
            txt = self.end_font.render(message, True, "#000000")
            txt_rect = txt.get_rect(center=(self.end_box.centerx, self.end_box.top + 100))
            display.blit(txt, txt_rect)
    
            self.replay_btn.draw()
            self.view_btn.draw()
    