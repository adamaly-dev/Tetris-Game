import pygame
import random
import json
from random import randint as rand

pygame.init()

MAX_WIDTH = 450
MAX_HEIGHT = 600
BLOCK_SIZE = 24
ORIGIN = (25, 80)
TABLE = (ORIGIN[0], ORIGIN[1], ORIGIN[0]+BLOCK_SIZE*10, ORIGIN[1]+BLOCK_SIZE*18)
SPAWN_POINT = (TABLE[0]+BLOCK_SIZE*4, TABLE[1])
#Play Again button
buttons = [(TABLE[0]+BLOCK_SIZE*10.67, TABLE[3]+BLOCK_SIZE, 110, 35)]

screen = pygame.display.set_mode((MAX_WIDTH, MAX_HEIGHT))
pygame.display.set_caption("Tetris")
clock = pygame.time.Clock()

class Block:
    blockies = json.load(open("Tetris/blockies.json", "r"))
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.picked = rand(0, len(self.blockies)-1)
        self.name = self.blockies[self.picked]["name"]
        self.color = self.blockies[self.picked]["color"]
        self.form = self.blockies[self.picked]["form"]
        self.nextMovey = 0
        self.nextMovex = 0
        self.nextDirectFall = 0
        self.nextRotate = 0
        self.deleteDelay = -1 # -1 doesn't touch the bottom
        self.future_blocks = [rand(0, len(self.blockies)-1) for _ in range(5)]
        self.can_swap = True
    def draw(self, screen):
        for i in range(len(self.form)):
            for j in range(len(self.form)):
                if self.form[i][j] == 1:
                    pygame.draw.rect(screen, self.color, (self.x+BLOCK_SIZE*j, self.y+BLOCK_SIZE*i, BLOCK_SIZE, BLOCK_SIZE))

    def rotate(self, x):
        if self.name == "O":
            return
        if self.nextRotate > 0:
            return
        new_form = [[0 for _ in range(len(self.form))] for _ in range(len(self.form))]
        for i in range(len(self.form)):
            for j in range(len(self.form)):
                new_form[i][j] = self.form[i][j]
        for _ in range(x):
            temp_form = [[0 for _ in range(len(self.form))] for _ in range(len(self.form))]
            for i in range(len(self.form)):
                for j in range(len(self.form)):
                    temp_form[j][len(self.form)-1-i] = new_form[i][j]
            new_form = temp_form

        #shifting rotation center
        shifts = []
        for i in range(0, 5):
            for j in range(0, 5):
                shifts.append(((i-2)*BLOCK_SIZE, (j-2)*BLOCK_SIZE))
        shifts.sort(key=lambda x: abs(x[0]) + abs(x[1]))

        for shift in shifts:
            canRotate = True
            for i in range(len(self.form)):
                for j in range(len(self.form)):
                    if new_form[i][j] == 1:
                        new_x = self.x + j*BLOCK_SIZE + shift[0]
                        new_y = self.y + i*BLOCK_SIZE + shift[1]
                        if not (TABLE[0] <= new_x <= TABLE[2]-BLOCK_SIZE and TABLE[1] <= new_y <= TABLE[3]-BLOCK_SIZE) or table[(new_y-TABLE[1])//BLOCK_SIZE][(new_x-TABLE[0])//BLOCK_SIZE] == 1:
                            canRotate = False
            if canRotate:
                self.x += shift[0]
                self.y += shift[1]
                self.form = new_form
                self.nextRotate = 5
                return
    def check(self, dx, dy):
        for i in range(len(self.form)):
            for j in range(len(self.form)):
                if self.form[i][j] == 1:
                    new_x = self.x + dx + j*BLOCK_SIZE
                    new_y = self.y + dy + i*BLOCK_SIZE
                    if not (TABLE[0] <= new_x <= TABLE[2]-BLOCK_SIZE and TABLE[1] <= new_y <= TABLE[3]-BLOCK_SIZE) or table[(new_y-TABLE[1])//BLOCK_SIZE][(new_x-TABLE[0])//BLOCK_SIZE] == 1:
                        return False
        return True
    def move(self, dx, dy, forced):
        if dx != 0:
            self.nextMovex = 2
        if self.check(dx, dy):
            self.x += dx
            self.y += dy
        if dy > 0:
            self.nextMovey = 0
            touchesBottom = False
            for i in range(len(self.form)):
                for j in range(len(self.form)):
                    if self.form[i][j] == 1:
                        x = self.x + j*BLOCK_SIZE
                        y = self.y + i*BLOCK_SIZE
                        if y >= TABLE[3] - BLOCK_SIZE or table[(y-TABLE[1])//BLOCK_SIZE+1][(x-TABLE[0])//BLOCK_SIZE] == 1:
                            touchesBottom = True
            if touchesBottom:
                if self.deleteDelay == -1:
                    self.deleteDelay = 5
                else:
                    self.deleteDelay -= 1
                if self.deleteDelay == 0 or forced:
                    self.deleteDelay = -1
                    return self.spawn(forced)
        return True
    def spawn(self, forced):
        global table, colorTable
        for i in range(len(self.form)):
            for j in range(len(self.form)):
                if self.form[i][j] == 1:                        
                    table[(self.y-TABLE[1])//BLOCK_SIZE+i][(self.x-TABLE[0])//BLOCK_SIZE+j] = 1
                    colorTable[(self.y-TABLE[1])//BLOCK_SIZE+i][(self.x-TABLE[0])//BLOCK_SIZE+j] = self.color
        self.picked = self.future_blocks[0]
        self.name = self.blockies[self.picked]["name"]
        self.color = self.blockies[self.picked]["color"]
        self.form = self.blockies[self.picked]["form"]
        self.x = SPAWN_POINT[0]
        self.y = SPAWN_POINT[1]
        self.future_blocks.pop(0)
        self.future_blocks.append(rand(0, len(self.blockies)-1))
        self.can_swap = True
        return False

#for drawing blocks
def draw_block(screen, init_x, init_y, color, form):
    first_i = first_j = 5
    for i in range(len(form)):
        for j in range(len(form)):
            if form[i][j] == 1:
                first_i = min(first_i, i)
                first_j = min(first_j, j)
                
    for i in range(len(form)):
        for j in range(len(form)):
            if form[i][j] == 1:
                pygame.draw.rect(screen, color, (init_x+BLOCK_SIZE*(j-first_j), init_y+BLOCK_SIZE*(i-first_i), BLOCK_SIZE, BLOCK_SIZE))

def redrawGameWindow():
    screen.fill((67, 86, 99))

    #draw main backgrounds
    pygame.draw.rect(screen, (33, 37, 49), (TABLE[0], TABLE[1], TABLE[2]-TABLE[0], TABLE[3]-TABLE[1]))
    pygame.draw.rect(screen, (49, 54, 71), (TABLE[0]+BLOCK_SIZE*10.67, TABLE[1], BLOCK_SIZE*6, TABLE[3]-TABLE[1]))
    pygame.draw.rect(screen, (162, 170, 219), (TABLE[0], TABLE[3]+BLOCK_SIZE*0.67, BLOCK_SIZE*16.7, 50))

    #draw table
    for i in range(0, 10):
        for j in range(0, 18):
            if table[j][i] == 1:
                pygame.draw.rect(screen, colorTable[j][i], (TABLE[0] + i*BLOCK_SIZE, TABLE[1] + j*BLOCK_SIZE, BLOCK_SIZE, BLOCK_SIZE))

    #draw future blocks
    for i in range(len(current_block.future_blocks)):
        draw_block(screen, TABLE[0]+BLOCK_SIZE*11.67, TABLE[1] + BLOCK_SIZE + i*BLOCK_SIZE*3, current_block.blockies[current_block.future_blocks[i]]["color"], current_block.blockies[current_block.future_blocks[i]]["form"])

    #end game condition
    if gameEnd:  
        current_block.color = (255, 56, 56, 128)
        pygame.draw.rect(screen, (49, 54, 71), (TABLE[0]+BLOCK_SIZE*10.67, TABLE[3]+BLOCK_SIZE, 110, 35))       
        text = font.render("Play again", 1, (255, 255, 255))
        screen.blit(text, (TABLE[0]+BLOCK_SIZE*11, TABLE[3]+BLOCK_SIZE+3))
    current_block.draw(screen)

    #draw lines of table
    for i in range(1, 10):
        pygame.draw.line(screen, (67, 86, 99), (TABLE[0]+i*BLOCK_SIZE, TABLE[1]), (TABLE[0]+i*BLOCK_SIZE, TABLE[3]))
    for i in range(1, 18):
        pygame.draw.line(screen, (67, 86, 99), (TABLE[0], TABLE[1]+i*BLOCK_SIZE), (TABLE[2], TABLE[1]+i*BLOCK_SIZE))
    for i in range(1, 6):
        pygame.draw.line(screen, (67, 86, 99), (TABLE[0]+(i+10.67)*BLOCK_SIZE, TABLE[1]), (TABLE[0]+(i+10.67)*BLOCK_SIZE, TABLE[3]))
    for i in range(1, 18):
        pygame.draw.line(screen, (67, 86, 99), (TABLE[0]+10.67*BLOCK_SIZE, TABLE[1]+i*BLOCK_SIZE), (TABLE[0]+16.67*BLOCK_SIZE, TABLE[1]+i*BLOCK_SIZE))
    #draw score
    text = font.render(f'Score: {score}', 1, (67, 86, 99))
    screen.blit(text, (TABLE[0]+10, TABLE[3]+BLOCK_SIZE*0.67+10))

    pygame.display.update()

def deleteRows():
    global score
    current_sum = 0
    hasRemoved = False
    i = 17
    while i >= 0:
        current_sum += sum(table[i])%10
        if sum(table[i]) == 10:
            del table[i]
            del colorTable[i]
            hasRemoved = True
            score += 10
            table.insert(0, [0 for _ in range(10)])
            colorTable.insert(0, [(0, 0, 0) for _ in range(10)])
            continue
        i -= 1
    if current_sum == 0 and hasRemoved:
        score += 500

current_block = Block(SPAWN_POINT[0], SPAWN_POINT[1])
table = [[0 for _ in range(10)] for _ in range(18)]
colorTable = [[(0, 0, 0) for _ in range(10)] for _ in range(18)]
font = pygame.font.SysFont('comicsans', 20, True)
score = 0
gameEnd = False
running = True

def resetGame():
    global table, colorTable, score, gameEnd, current_block
    table = [[0 for _ in range(10)] for _ in range(18)]
    colorTable = [[(0, 0, 0) for _ in range(10)] for _ in range(18)]
    score = 0
    gameEnd = False
    current_block = Block(SPAWN_POINT[0], SPAWN_POINT[1])

while running:
    clock.tick(30)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if gameEnd:
            mouse_pos = pygame.mouse.get_pos()
            if buttons[0][0] <= mouse_pos[0] <= buttons[0][0]+buttons[0][2] and buttons[0][1] <= mouse_pos[1] <= buttons[0][1]+buttons[0][3]:
                pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_HAND)
                if event.type == pygame.MOUSEBUTTONDOWN:
                    resetGame()
                    pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW)
            else:
                pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW)

    for i in range(len(current_block.form)):
        for j in range(len(current_block.form)):
            if current_block.form[i][j] == 1:
                if table[(current_block.y-TABLE[1])//BLOCK_SIZE+i][(current_block.x-TABLE[0])//BLOCK_SIZE+j] == 1:
                    gameEnd = True        
        
    keys = pygame.key.get_pressed()
    
    if not gameEnd:
        if keys[pygame.K_c] and current_block.can_swap:
            current_block.can_swap = False
            current_block.picked, current_block.future_blocks[0] = current_block.future_blocks[0], current_block.picked
            current_block.name = current_block.blockies[current_block.picked]["name"]
            current_block.color = current_block.blockies[current_block.picked]["color"]
            current_block.form = current_block.blockies[current_block.picked]["form"]
            current_block.x = SPAWN_POINT[0]
            current_block.y = SPAWN_POINT[1]
        if keys[pygame.K_LEFT] and current_block.nextMovex == 0:
            current_block.move(-BLOCK_SIZE, 0, False)
        elif keys[pygame.K_RIGHT] and current_block.nextMovex == 0:
            current_block.move(BLOCK_SIZE, 0, False)
        if keys[pygame.K_UP] or keys[pygame.K_z]:
            current_block.rotate(1)
        elif keys[pygame.K_x]:
            current_block.rotate(3)
        if keys[pygame.K_DOWN] or current_block.nextMovey == 0:
            current_block.move(0, BLOCK_SIZE, False)
        if keys[pygame.K_SPACE] and current_block.nextDirectFall == 0:
            while(current_block.move(0, BLOCK_SIZE, True)):
                pass
            current_block.nextDirectFall = 7
        current_block.nextRotate = max(0, current_block.nextRotate - 1)
        current_block.nextMovex = max(0, current_block.nextMovex - 1)
        current_block.nextDirectFall = max(0, current_block.nextDirectFall - 1)
        current_block.nextMovey = (current_block.nextMovey + 1) % 20
        deleteRows()
    redrawGameWindow()


pygame.quit()