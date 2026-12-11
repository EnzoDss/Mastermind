import pygame

class UIAnchors:
    def __init__(self):
        self.TOP_LEFT = (5, 5)
        self.TOP_CENTER = (int(pygame.display.get_surface().get_size()[0] / 2), 5)
        self.TOP_RIGHT = (int(pygame.display.get_surface().get_size()[0] - 5), 5)
        
        self.CENTER_LEFT = (5, int(pygame.display.get_surface().get_size()[1] / 2))
        self.CENTER_CENTER = (int(pygame.display.get_surface().get_size()[0] / 2), int(pygame.display.get_surface().get_size()[1] / 2))
        self.CENTER_RIGHT = (int(pygame.display.get_surface().get_size()[0] - 5), int(pygame.display.get_surface().get_size()[1] / 2))
        
        self.BOTTOM_LEFT = (5, int(pygame.display.get_surface().get_size()[1] - 5))
        self.BOTTOM_CENTER = (5, int(pygame.display.get_surface().get_size()[1] / 2))
        self.BOTTOM_RIGHT = (int(pygame.display.get_surface().get_size()[0] - 5), int(pygame.display.get_surface().get_size()[1] - 5))

class UIHandler:
    @staticmethod
    def write_text(display: pygame.Surface, message: str, pos: tuple[int, int]=(5, 5), color: str="#000000", font: str="Arial", size: int=75, offset_x: int=0, offset_y: int=0):
        f = pygame.font.SysFont(font, size)
        pos = UIHandler.change_pos(pos, f.size(message), offset_x, offset_y)
        display.blit(f.render(message, True, color),  pos)

    @staticmethod
    def snap_at(size: tuple[int, int], pos: tuple[int, int]=(5, 5), offset_x: int=0, offset_y: int=0):
        pos = UIHandler.change_pos(pos, size, offset_x, offset_y)
        return pos

    @staticmethod
    def change_pos(pos: tuple[int, int], size: tuple[int, int], offset_x: int, offset_y: int) -> tuple[int, int]:
        anchor = UIAnchors()
        match pos:
            case anchor.TOP_LEFT:
                pos = (pos[0] + offset_x, pos[1] + offset_y)
            case anchor.TOP_CENTER:
                pos = (int(pos[0] - size[0] / 2 + offset_x), pos[1] + offset_y)
            case anchor.TOP_RIGHT:
                pos = (pos[0] - size[0] + offset_x, pos[1] + offset_y)

            case anchor.CENTER_LEFT:
                pos = (pos[0] + offset_x, int(pos[1] - size[1] / 2 + offset_y))
            case anchor.CENTER_CENTER:
                print(pos)
                pos = (int(pos[0] - size[0] / 2 + offset_x), int(pos[1] - size[1] / 2 + offset_y))
                print(pos, size)
            case anchor.CENTER_RIGHT:
                pos = (pos[0] - size[0] + offset_x, int(pos[1] - size[1] / 2 + offset_y))

            case anchor.BOTTOM_LEFT:
                pos = (pos[0] + offset_x, pos[1] - size[1])
            case anchor.BOTTOM_CENTER:
                pos = (int(pos[0] - size[0] / 2 + offset_x), int(pos[1] - size[1] + offset_y))
            case anchor.BOTTOM_RIGHT:
                pos = (pos[0] - size[0] + offset_x, pos[1] - size[1] + offset_y)
        return pos
