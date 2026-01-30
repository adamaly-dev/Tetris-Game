import random
import json
import pygame
from random import randint as rand
from Block import Block
from Textbox import Textbox

class Game:
    def __init__(self, screen):
        self.font = pygame.font.SysFont("rubik", 20)
        self.font_large = pygame.font.SysFont("rubik", 40)
        self.screen = screen
        self.table = [[0 for _ in range(10)] for _ in range(18)]
        self.colorTable = [[(0, 0, 0) for _ in range(10)] for _ in range(18)]
        self.origin = (25, 80)   
        self.block_size = 24
        self.coord = (self.origin[0], self.origin[1], self.origin[0]+self.block_size*10, self.origin[1]+self.block_size*18)
        self.spawn_point = (self.coord[0]+self.block_size*4, self.coord[1])
        self.frequency = [0, 0, 0, 0, 0, 0, 0]
        self.blocks = [Block(self.spawn_point[0], self.spawn_point[1], activated=True, block_size=self.block_size, coord = self.coord, frequency=self.frequency)]
        self.frequency[self.blocks[0].picked] += 1
        for i in range(1, 6):
            self.blocks.append(Block(self.coord[0]+self.block_size*11.67, self.coord[1] + self.block_size + (i-1)*self.block_size*3, activated=False, block_size=self.block_size, coord = self.coord, frequency=self.frequency))
            self.frequency[self.blocks[i].picked] += 1
        #Play Again button
        self.buttons = [(self.coord[0]+self.block_size*9.67, self.coord[3]+self.block_size, 110, 35), (10, 10, 40, 40), (280+self.block_size*3, 15, 65, 30)]      
        self.score = 0
        self.gameEnd = False
        self.can_swap = True
        self.input_user = Textbox(self.screen, 10+self.block_size*3, 15, 250, 30, bgcolor=(255, 255, 255), color=(0, 0, 0), font_size=16)
        self.can_save = True
    def resetGame(self):
        self.table = [[0 for _ in range(10)] for _ in range(18)]
        self.colorTable = [[(0, 0, 0) for _ in range(10)] for _ in range(18)]
        self.score = 0
        self.gameEnd = False
        self.can_swap = True
        self.can_save = True
        self.input_user.text = ""
        self.frequency = [0, 0, 0, 0, 0, 0, 0]
        self.blocks = [Block(self.spawn_point[0], self.spawn_point[1], activated=True, block_size=self.block_size, coord = self.coord, frequency=self.frequency)]
        self.frequency[self.blocks[0].picked] += 1
        for i in range(1, 6):
            self.blocks.append(Block(self.coord[0]+self.block_size*11.67, self.coord[1] + self.block_size + (i-1)*self.block_size*3, activated=False, block_size=self.block_size, coord = self.coord, frequency=self.frequency))
            self.frequency[self.blocks[i].picked] += 1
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
            pygame.draw.rect(self.screen, (49, 54, 71), self.buttons[0])       
            text = self.font.render("Play again", 1, (255, 255, 255))
            self.screen.blit(text, (self.buttons[0][0]+7, self.buttons[0][1]+5))
        #draw blocks
        for i in range(self.gameEnd, len(self.blocks)):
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
        pygame.draw.line(self.screen, (255, 56, 56), (self.coord[0], self.coord[1]+3*self.block_size), (self.coord[2], self.coord[1]+3*self.block_size))
        #draw score
        text = self.font.render(f'Score: {self.score}', 1, (67, 86, 99))
        self.screen.blit(text, (self.coord[0]+10, self.coord[3]+self.block_size*0.67+10))

        #draw return to main menu button
        
        if self.gameEnd:
            pygame.draw.rect(self.screen, (217, 217, 217), self.buttons[1])
        else:
            pygame.draw.rect(self.screen, (57, 57, 57), self.buttons[1])
        pygame.draw.rect(self.screen, (33, 37, 49), self.buttons[1], 2)
        text = self.font_large.render("<", 1, (33, 37, 49))
        self.screen.blit(text, (self.buttons[1][0]+10, self.buttons[1][1]-5))
        
        #input username box and save button
        if self.gameEnd:
            self.input_user.redrawGameWindow()  
            pygame.draw.rect(self.screen, (217, 217, 217), self.buttons[2])  
            pygame.draw.rect(self.screen, (33, 37, 49), self.buttons[2], 2)  
            text = self.font.render("Save", 1, (33, 37, 49))
            self.screen.blit(text, (self.buttons[2][0]+10, self.buttons[2][1]+4))   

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
                self.blocks.append(Block(self.coord[0]+self.block_size*11.67, self.coord[1] + self.block_size + (i-1)*self.block_size*3, activated=False, block_size=self.block_size, coord = self.coord, frequency=self.frequency))
                self.frequency[self.blocks[i].picked] += 1
            else:
                self.blocks[i].x = self.coord[0]+self.block_size*11.67
                self.blocks[i].y = self.coord[1] + self.block_size + (i-1)*self.block_size*3

    def checkCollision(self):
        for i in range(0, 3):
            for j in range(0, 10):
                if self.table[i][j] == 1:
                    self.gameEnd = True
                    self.colorTable[i][j] = (255, 56, 56)
        return self.gameEnd

    def saveScore(self):
        data = {}
        with open("Tetris/scores.json", "r") as file:
            data = json.load(file)
        exists = False
        for i in data:
            if i["username"] == self.input_user.text:
                i["score"] = max(i["score"], self.score)
                exists = True
                break
        if not exists:
            data.append({
                "username": self.input_user.text,
                "score": self.score
            })
        with open("Tetris/scores.json", "w") as file:
            json.dump(data, file, indent=4)
        self.can_save = False
        self.input_user.text = "Score Saved!"

    def controls(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return -1 #quit game
            if self.gameEnd:
                if pygame.Rect(self.buttons[0]).collidepoint(pygame.mouse.get_pos()):
                    pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_HAND)
                    if event.type == pygame.MOUSEBUTTONDOWN:
                        pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW)
                        self.resetGame() #Play again
                elif pygame.Rect(self.buttons[1]).collidepoint(pygame.mouse.get_pos()):
                    self.input_user.active = False
                    pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_HAND)
                    if event.type == pygame.MOUSEBUTTONDOWN:
                        pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW)
                        self.resetGame()
                        return 1 #go back to main menu
                elif pygame.Rect(self.buttons[2]).collidepoint(pygame.mouse.get_pos()):
                    pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_HAND)
                    if event.type == pygame.MOUSEBUTTONDOWN:
                        pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW)
                        if self.can_save and self.score > 0 and len(self.input_user.text) > 0:
                            self.saveScore() #save score
                    self.input_user.active = False
                elif pygame.Rect(self.input_user.coord).collidepoint(pygame.mouse.get_pos()):
                    pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_IBEAM)
                    if event.type == pygame.MOUSEBUTTONUP and self.can_save:
                        self.input_user.active = True
                    if self.input_user.active and event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_BACKSPACE:
                            if len(self.input_user.text) > 0:
                                self.input_user.text = self.input_user.text[:-1]
                        elif len(self.input_user.text) < 20:
                            self.input_user.text += event.unicode
                else:
                    self.input_user.active = False
                    pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW)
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
            

        return 0