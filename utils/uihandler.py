import pygame

class UIAnchors:
    def __init__(self):
        self.TOP_LEFT = (5, 5)
        self.TOP_CENTER = (pygame.display.get_surface().get_size()[0] / 2, 5)
        self.TOP_RIGHT = (pygame.display.get_surface().get_size()[0] - 5, 5)
        
        self.CENTER_LEFT = (5, pygame.display.get_surface().get_size()[1] / 2)
        self.CENTER_CENTER = (pygame.display.get_surface().get_size()[0] / 2, pygame.display.get_surface().get_size()[1] / 2)
        self.CENTER_RIGHT = (pygame.display.get_surface().get_size()[0] - 5, pygame.display.get_surface().get_size()[1] / 2)
        
        self.BOTTOM_LEFT = (5, pygame.display.get_surface().get_size()[1] - 5)
        self.BOTTOM_CENTER = (5, pygame.display.get_surface().get_size()[1] / 2)
        self.BOTTOM_RIGHT = (pygame.display.get_surface().get_size()[0] - 5, pygame.display.get_surface().get_size()[1] - 5)

class UIHandler:
    def write_text(display: pygame.Surface, message: str, pos: tuple[int, int]=(5, 5), color: str="#000000", font: str="Arial", size: int=75, offset_x: int=0, offset_y: int=0):
        f = pygame.font.SysFont(font, size)


        anchor = UIAnchors()
        match pos:
            case anchor.TOP_LEFT:
                pos = (pos[0] + offset_x, pos[1] + offset_y)
            case anchor.TOP_CENTER:
                pos = (pos[0] - f.size(message)[0] / 2 + offset_x, pos[1] + offset_y)
            case anchor.TOP_RIGHT:
                pos = (pos[0] - f.size(message)[0] + offset_x, pos[1] + offset_y)

            case anchor.CENTER_LEFT:
                pos = (pos[0] + offset_x, pos[1] - f.size(message)[1] / 2 + offset_y)
            case anchor.CENTER_CENTER:
                pos = (pos[0] - f.size(message)[0] / 2 + offset_x, pos[1] - f.size(message)[1] / 2 + offset_y)
            case anchor.CENTER_RIGHT:
                pos = (pos[0] - f.size(message)[0] + offset_x, pos[1] - f.size(message)[1] / 2 + offset_y)

            case anchor.BOTTOM_LEFT:
                pos = (pos[0] + offset_x, pos[1] - f.size(message)[1])
            case anchor.BOTTOM_CENTER:
                pos = (pos[0] - f.size(message)[0] / 2 + offset_x, pos[1] - f.size(message)[1] + offset_y)
            case anchor.BOTTOM_RIGHT:
                pos = (pos[0] - f.size(message)[0] + offset_x, pos[1] - f.size(message)[1] + offset_y)

        display.blit(f.render(message, True, color),  pos)

    def write_object(display: pygame.Surface, obj, pos: tuple[int, int]=(5, 5), scale: int=1.0, offset_x: int=0, offset_y: int=0):
        size = (obj.borders[2], obj.borders[3])

        anchor = UIAnchors()
        match pos:
            case anchor.TOP_LEFT:
                pos = (pos[0] + offset_x, pos[1] + offset_y)
            case anchor.TOP_CENTER:
                pos = (pos[0] - size[0] / 2 + offset_x, pos[1] + offset_y)
            case anchor.TOP_RIGHT:
                pos = (pos[0] - size[0] + offset_x, pos[1] + offset_y)

            case anchor.CENTER_LEFT:
                pos = (pos[0] + offset_x, pos[1] - size[1] / 2 + offset_y)
            case anchor.CENTER_CENTER:
                pos = (pos[0] - size[0] / 2 + offset_x, pos[1] - size[1] / 2 + offset_y)
            case anchor.CENTER_RIGHT:
                pos = (pos[0] - size[0] + offset_x, pos[1] - size[1] / 2 + offset_y)

            case anchor.BOTTOM_LEFT:
                pos = (pos[0] + offset_x, pos[1] - size[1])
            case anchor.BOTTOM_CENTER:
                pos = (pos[0] - size[0] / 2 + offset_x, pos[1] - size[1] + offset_y)
            case anchor.BOTTOM_RIGHT:
                pos = (pos[0] - size[0] + offset_x, pos[1] - size[1] + offset_y)

        obj.borders = (pos[0], pos[1], size[0], size[1])

