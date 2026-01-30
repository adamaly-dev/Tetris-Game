import pygame
import json

class Leaderboard:
    def __init__(self, screen):
        self.screen = screen
        self.font_large = pygame.font.SysFont("rubik", 40)
        self.font = pygame.font.SysFont("rubik", 35)
        self.font_small = pygame.font.SysFont("rubik", 25)
        self.font_smallL = pygame.font.SysFont("rubik", 18)
        self.bg = pygame.image.load("Tetris/leaderboard_bg.png")
        self.buttons = [(10, 10, 40, 40), (340, 565, 50, 30), (388, 565, 50, 30)]
        self.page = 1
        self.max_rank = len(json.load(open("Tetris/scores.json")))
    def redrawGameWindow(self):
        self.screen.blit(self.bg, (0, 0))
        #return to main menu button
        pygame.draw.rect(self.screen, (217, 217, 217), self.buttons[0])
        pygame.draw.rect(self.screen, (33, 37, 49), self.buttons[0], 2)
        text = self.font_large.render("<", 1, (33, 37, 49))
        self.screen.blit(text, (self.buttons[0][0]+10, self.buttons[0][1]-5))
        #scores 
        data = json.load(open("Tetris/scores.json"))
        self.max_rank = len(data)
        data.sort(key=lambda x: x['score'], reverse=True)
        for i in range(5*(self.page-1), 5*self.page):
            text = self.font.render(f"#{i+1}", 1, (33, 37, 49))
            self.screen.blit(text, (30, 100 + (i%5)*100))
            if i >= len(data):
                text = self.font.render("N/A", 1, (33, 37, 49))
            else:
                text = self.font.render(f"{data[i]['username']} - {data[i]['score']}", 1, (33, 37, 49))
            self.screen.blit(text, (120, 100 + (i%5)*100))
        text = self.font_smallL.render(f"Page {self.page}", 1, (33, 37, 49))
        self.screen.blit(text, (40, 570))

        #page buttons
        if self.page > 1:
            pygame.draw.rect(self.screen, (230, 126, 34), self.buttons[1])
        else:
            pygame.draw.rect(self.screen, (57, 57, 57), self.buttons[1])
        pygame.draw.rect(self.screen, (33, 37, 49), self.buttons[1], 2)
        if self.page*5 < self.max_rank:
            pygame.draw.rect(self.screen, (230, 126, 34), self.buttons[2])
        else:
            pygame.draw.rect(self.screen, (57, 57, 57), self.buttons[2])
        pygame.draw.rect(self.screen, (33, 37, 49), self.buttons[2], 2)
        text = self.font_small.render("<", 1, (33, 37, 49))
        self.screen.blit(text, (self.buttons[1][0]+18, self.buttons[1][1]-2))
        text = self.font_small.render(">", 1, (33, 37, 49))
        self.screen.blit(text, (self.buttons[2][0]+20, self.buttons[2][1]-2))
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
            if pygame.Rect(self.buttons[1]).collidepoint(mouse_pos) and self.page > 1:
                pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_HAND)
                if event.type == pygame.MOUSEBUTTONDOWN:
                    self.page -= 1
                    pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW)
            if pygame.Rect(self.buttons[2]).collidepoint(mouse_pos) and self.page*5 < self.max_rank:
                pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_HAND)
                if event.type == pygame.MOUSEBUTTONDOWN:
                    self.page += 1
                    pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW)
        return 0