import random
import json
import pygame
from random import randint as rand
import Block

class Game:
    def __init__(self, screen):
        self.font = pygame.font.SysFont("rubik", 20)
        self.screen = screen
        self.table = [[0 for _ in range(10)] for _ in range(18)]
        self.colorTable = [[(0, 0, 0) for _ in range(10)] for _ in range(18)]
        self.origin = (25, 80)   
        self.block_size = 24
        self.coord = (self.origin[0], self.origin[1], self.origin[0]+self.block_size*10, self.origin[1]+self.block_size*18)
        self.spawn_point = (self.coord[0]+self.block_size*4, self.coord[1])
        self.blocks = [Block.Block(self.spawn_point[0], self.spawn_point[1], activated=True, block_size=self.block_size, coord = self.coord)]
        for i in range(1, 6):
            self.blocks.append(Block.Block(self.coord[0]+self.block_size*11.67, self.coord[1] + self.block_size + (i-1)*self.block_size*3, activated=False, block_size=self.block_size, coord = self.coord))
        #Play Again button
        self.buttons = [(self.coord[0]+self.block_size*6.67, self.coord[3]+self.block_size, 200, 35)]      
        self.score = 0
        self.gameEnd = False
        self.can_swap = True
    def resetGame(self):
        self.table = [[0 for _ in range(10)] for _ in range(18)]
        self.colorTable = [[(0, 0, 0) for _ in range(10)] for _ in range(18)]
        self.score = 0
        self.gameEnd = False
        self.can_swap = True
        self.blocks = [Block.Block(self.spawn_point[0], self.spawn_point[1], activated=True, block_size=self.block_size, coord = self.coord)]
        for i in range(1, 6):
            self.blocks.append(Block.Block(self.coord[0]+self.block_size*11.67, self.coord[1] + self.block_size + (i-1)*self.block_size*3, activated=False, block_size=self.block_size, coord = self.coord))
    def deleteRows(self):
        current_sum = 0
        hasRemoved = False
        i = 17
        while i >= 0:
            current_sum += sum(self.table[i])%10
            if sum(self.table[i]) == 10:
                del self.table[i]
                del self.colorTable[i]
                hasRemoved = True
                self.score += 10
                self.table.insert(0, [0 for _ in range(10)])
                self.colorTable.insert(0, [(0, 0, 0) for _ in range(10)])
                continue
            i -= 1
        if current_sum == 0 and hasRemoved:
            self.score += 500
    def redrawGameWindow(self):
        self.screen.fill((67, 86, 99))

        #draw main backgrounds
        pygame.draw.rect(self.screen, (33, 37, 49), (self.coord[0], self.coord[1], self.coord[2]-self.coord[0], self.coord[3]-self.coord[1]))
        pygame.draw.rect(self.screen, (49, 54, 71), (self.coord[0]+self.block_size*10.67, self.coord[1], self.block_size*6, self.coord[3]-self.coord[1]))
        pygame.draw.rect(self.screen, (162, 170, 219), (self.coord[0], self.coord[3]+self.block_size*0.67, self.block_size*16.7, 50))

        #draw table
        for i in range(0, 10):
            for j in range(0, 18):
                if self.table[j][i] == 1:
                    pygame.draw.rect(self.screen, self.colorTable[j][i], (self.coord[0] + i*self.block_size, self.coord[1] + j*self.block_size, self.block_size, self.block_size))

        #end game condition
        if self.gameEnd:  
            self.blocks[0].color = (255, 56, 56, 128)
            pygame.draw.rect(self.screen, (49, 54, 71), self.buttons[0])       
            text = self.font.render("Press P to play again", 1, (255, 255, 255))
            self.screen.blit(text, (self.coord[0]+self.block_size*6.86, self.coord[3]+self.block_size+3))
        #draw blocks
        for i in range(0, len(self.blocks)):
            self.blocks[i].draw(self.screen, self.coord[0]+self.block_size*11.67, self.coord[1] + self.block_size + i*self.block_size*3, self.blocks[i].color, self.blocks[i].form)
        #draw lines of table
        for i in range(1, 10):
            pygame.draw.line(self.screen, (67, 86, 99), (self.coord[0]+i*self.block_size, self.coord[1]), (self.coord[0]+i*self.block_size, self.coord[3]))
        for i in range(1, 18):
            pygame.draw.line(self.screen, (67, 86, 99), (self.coord[0], self.coord[1]+i*self.block_size), (self.coord[2], self.coord[1]+i*self.block_size))
        for i in range(1, 6):
            pygame.draw.line(self.screen, (67, 86, 99), (self.coord[0]+(i+10.67)*self.block_size, self.coord[1]), (self.coord[0]+(i+10.67)*self.block_size, self.coord[3]))
        for i in range(1, 18):
            pygame.draw.line(self.screen, (67, 86, 99), (self.coord[0]+10.67*self.block_size, self.coord[1]+i*self.block_size), (self.coord[0]+16.67*self.block_size, self.coord[1]+i*self.block_size))
        #draw score
        text = self.font.render(f'Score: {self.score}', 1, (67, 86, 99))
        self.screen.blit(text, (self.coord[0]+10, self.coord[3]+self.block_size*0.67+10))

        pygame.display.update()

    def addBlock(self):
        if self.gameEnd:
            return
        self.can_swap = True
        self.blocks.pop(0)
        self.blocks[0].activated = True
        self.blocks[0].x = self.spawn_point[0]
        self.blocks[0].y = self.spawn_point[1]
        for i in range(1, 6):
            if i == len(self.blocks):
                self.blocks.append(Block.Block(self.coord[0]+self.block_size*11.67, self.coord[1] + self.block_size + (i-1)*self.block_size*3, activated=False, block_size=self.block_size, coord = self.coord))
            else:
                self.blocks[i].x = self.coord[0]+self.block_size*11.67
                self.blocks[i].y = self.coord[1] + self.block_size + (i-1)*self.block_size*3

    def checkCollision(self):
        if not self.gameEnd:
            for i in range(len(self.blocks[0].form)):
                for j in range(len(self.blocks[0].form)):
                    if self.blocks[0].form[i][j] == 1:
                        if self.table[(self.blocks[0].y-self.coord[1])//self.block_size+i][(self.blocks[0].x-self.coord[0])//self.block_size+j] == 1:
                            self.gameEnd = True
                            return True
        return False or self.gameEnd

    def controls(self):
        keys = pygame.key.get_pressed()
        
        self.checkCollision()

        if not self.gameEnd:
            if keys[pygame.K_c] and self.can_swap:
                self.can_swap = False
                self.blocks[1].picked, self.blocks[0].picked = self.blocks[0].picked, self.blocks[1].picked
                self.blocks[0].name = self.blocks[0].blockies[self.blocks[0].picked]["name"]
                self.blocks[0].color = self.blocks[0].blockies[self.blocks[0].picked]["color"]
                self.blocks[0].form = self.blocks[0].blockies[self.blocks[0].picked]["form"]
                self.blocks[0].x = self.spawn_point[0]
                self.blocks[0].y = self.spawn_point[1]
                self.blocks[1].name = self.blocks[1].blockies[self.blocks[1].picked]["name"]
                self.blocks[1].color = self.blocks[1].blockies[self.blocks[1].picked]["color"]
                self.blocks[1].form = self.blocks[1].blockies[self.blocks[1].picked]["form"]
                if self.checkCollision():
                    print("Collision after swap")
                    return
            if keys[pygame.K_LEFT] and self.blocks[0].nextMovex == 0:
                self.blocks[0].move(-self.block_size, 0, False, self.table, self.colorTable)
            elif keys[pygame.K_RIGHT] and self.blocks[0].nextMovex == 0:
                self.blocks[0].move(self.block_size, 0, False, self.table, self.colorTable)
            if keys[pygame.K_UP] or keys[pygame.K_z]:
                self.blocks[0].rotate(1, self.table)
            elif keys[pygame.K_x]:
                self.blocks[0].rotate(3, self.table)
            if keys[pygame.K_DOWN] or self.blocks[0].nextMovey == 0:
                deleted = not self.blocks[0].move(0, self.block_size, False, self.table, self.colorTable)
                if deleted:
                    self.addBlock()
                if self.checkCollision():
                    print("Collision after move")
                    return
            if keys[pygame.K_SPACE] and self.blocks[0].nextDirectFall == 0:
                while(self.blocks[0].move(0, self.block_size, True, self.table, self.colorTable)):
                    pass
                self.addBlock()
                if self.checkCollision():
                    print("Collision after direct fall")
                    return
                self.blocks[0].nextDirectFall = 7
            self.blocks[0].nextRotate = max(0, self.blocks[0].nextRotate - 1)
            self.blocks[0].nextMovex = max(0, self.blocks[0].nextMovex - 1)
            self.blocks[0].nextDirectFall = max(0, self.blocks[0].nextDirectFall - 1)
            self.blocks[0].nextMovey = (self.blocks[0].nextMovey + 1) % 20
            self.deleteRows()
        else:
            if keys[pygame.K_p]:
                self.resetGame()