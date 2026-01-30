import pygame

class Controls:
    def __init__(self, screen):
        self.screen = screen
        self.font = pygame.font.SysFont("rubik", 40)
        self.bg = pygame.image.load("Tetris/controls_bg.png")
        self.buttons = [(10, 10, 40, 40)]
    def redrawGameWindow(self):
        self.screen.blit(self.bg, (0, 0))

        #Go back to main menu
        pygame.draw.rect(self.screen, (217, 217, 217), self.buttons[0])
        pygame.draw.rect(self.screen, (33, 37, 49), self.buttons[0], 2)
        text = self.font.render("<", 1, (33, 37, 49))
        self.screen.blit(text, (self.buttons[0][0]+10, self.buttons[0][1]-5))

        pygame.display.update()
    def controls(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return -1 # quit game
            mouse_pos = pygame.mouse.get_pos()
            pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW)
            if pygame.Rect(self.buttons[0]).collidepoint(mouse_pos):
                pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_HAND)
                if event.type == pygame.MOUSEBUTTONDOWN:
                    pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW)
                    return 1 #return back
        return 0