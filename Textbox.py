import pygame

class Textbox:
    def __init__(self, screen, x, y, width, height, bgcolor = (255, 255, 255), color = (0, 0, 0), font_size=16):
        self.screen = screen
        self.coord = (x, y, width, height)
        self.bgcolor = bgcolor
        self.color = color
        self.font = pygame.font.SysFont("rubik", font_size)
        self.text = ""
        self.active = False
    def redrawGameWindow(self):
        pygame.draw.rect(self.screen, self.bgcolor, self.coord)
        txt_surface = self.font.render(self.text, True, self.color)
        if len(self.text) == 0:
            txt_surface = self.font.render("Enter your username", True, (150, 150, 150))
        self.screen.blit(txt_surface, (self.coord[0]+5, self.coord[1]+5))