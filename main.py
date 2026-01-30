import pygame
import random
import json
from random import randint as rand
import Game

pygame.init()

MAX_WIDTH = 450
MAX_HEIGHT = 600

screen = pygame.display.set_mode((MAX_WIDTH, MAX_HEIGHT))
pygame.display.set_caption("Tetris")
clock = pygame.time.Clock()
game = Game.Game(screen)
running = True

def redrawGameWindow():
    screen.blit(bg, (0, 0))
    pygame.display.update()


while running:
    clock.tick(30)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    game.redrawGameWindow()
    game.controls() 


pygame.quit()