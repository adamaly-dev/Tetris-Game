import pygame
import random
import json
from random import randint as rand
from Game import Game
from Controls import Controls
from Leaderboard import Leaderboard

pygame.init()

MAX_WIDTH = 450
MAX_HEIGHT = 600

screen = pygame.display.set_mode((MAX_WIDTH, MAX_HEIGHT))
pygame.display.set_caption("Tetris")
clock = pygame.time.Clock()
game_page = Game(screen)
controls_page = Controls(screen)
leaderboard_page = Leaderboard(screen)
running = True
bg = pygame.image.load("Tetris/mainmenu_bg.png")
#pages: main_menu => 0, game => 1, controls => 2, leaderboard => 3
buttons = [(114, 250, 222, 54), (114, 350, 222, 54), (114, 450, 222, 54)]
current_page = 0

def redrawGameWindow():
    screen.blit(bg, (0, 0))
    font = pygame.font.SysFont('rubik', 25)

    pygame.draw.rect(screen, (217, 217, 217), buttons[0])  # Start Button
    pygame.draw.rect(screen, (33, 37, 49), buttons[0], 2)  
    text = font.render("Start", 1, (33, 37, 49))
    screen.blit(text, (MAX_WIDTH//2 - text.get_width()//2, 263))

    pygame.draw.rect(screen, (217, 217, 217), buttons[1])  # Controls Button
    pygame.draw.rect(screen, (33, 37, 49), buttons[1], 2)  
    text = font.render("Controls", 1, (33, 37, 49))
    screen.blit(text, (MAX_WIDTH//2 - text.get_width()//2, 363))

    pygame.draw.rect(screen, (217, 217, 217), buttons[2])  # Leaderboard Button
    pygame.draw.rect(screen, (33, 37, 49), buttons[2], 2)  
    text = font.render("Leaderboard", 1, (33, 37, 49))
    screen.blit(text, (MAX_WIDTH//2 - text.get_width()//2, 463))

    pygame.display.update()

def controls():
    global current_page, buttons
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            return -1 # quit game
        mouse_pos = pygame.mouse.get_pos()
        pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW)
        for i in range(0, 3):
            if pygame.Rect(buttons[i]).collidepoint(mouse_pos):
                hovered = True
                pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_HAND)
                if event.type == pygame.MOUSEBUTTONDOWN:
                    current_page = i+1
                    pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW)
                    return 0
    return 0

while running:
    clock.tick(30)
    if current_page == 0:
        redrawGameWindow()
        if controls() == -1:
            running = False
    elif current_page == 1:
        game_page.redrawGameWindow()
        ret = game_page.controls()
        if ret == -1:
            running = False
        elif ret == 1:
            current_page = 0
    elif current_page == 2:
        controls_page.redrawGameWindow()
        ret = controls_page.controls()
        if ret == -1:
            running = False
        elif ret == 1:
            current_page = 0
    elif current_page == 3:
        leaderboard_page.redrawGameWindow()
        ret = leaderboard_page.controls()
        if ret == -1:
            running = False
        elif ret == 1:
            current_page = 0

pygame.quit()