import random
import json
import pygame
from random import randint as rand

class Block:
    blockies = json.load(open("Tetris/blockies.json", "r"))
    def __init__(self, x, y, activated = False, block_size = 24, coord = (25, 80, 25+10*24, 80+18*24), frequency = [0,0,0,0,0,0,0]):
        self.x = x
        self.y = y
        self.coord = coord
        self.block_size = block_size
        sum = 0
        mnm = min(frequency)
        for f in frequency:
            if f > mnm+2:
                sum += 0
            else:
                sum += 106**(2-(f-mnm))
        pos = rand(0, sum-1)
        self.picked = 0
        for f in frequency:
            x = 106**(2-(f-mnm))
            if f > mnm+2:
                x = 0
            if pos < x:
                break
            pos -= x
            self.picked += 1
        self.name = self.blockies[self.picked]["name"]
        self.color = self.blockies[self.picked]["color"]
        self.form = self.blockies[self.picked]["form"]
        self.nextMovey = 0
        self.nextMovex = 0
        self.nextDirectFall = 0
        self.nextRotate = 0
        self.deleteDelay = -1 # -1 doesn't touch the bottom
        self.activated = activated
    def draw(self, screen, init_x = 0, init_y = 0, color = (0,0,0), form = [[]]):
        if self.activated:
            for i in range(len(self.form)):
                for j in range(len(self.form)):
                    if self.form[i][j] == 1:
                        pygame.draw.rect(screen, self.color, (self.x+self.block_size*j, self.y+self.block_size*i, self.block_size, self.block_size))
        else:
            first_i = first_j = 5
            for i in range(len(form)):
                for j in range(len(form)):
                    if form[i][j] == 1:
                        first_i = min(first_i, i)
                        first_j = min(first_j, j)
                        
            for i in range(len(form)):
                for j in range(len(form)):
                    if form[i][j] == 1:
                        pygame.draw.rect(screen, color, (self.x+self.block_size*(j-first_j), self.y+self.block_size*(i-first_i), self.block_size, self.block_size))

    def rotate(self, x, table):
        if self.name == "O":
            return
        if self.nextRotate > 0:
            return
        new_form = [[0 for _ in range(len(self.form))] for _ in range(len(self.form[0]))]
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
                shifts.append(((i-2)*self.block_size, (j-2)*self.block_size))
        shifts.sort(key=lambda x: abs(x[0]) + abs(x[1]))

        for shift in shifts:
            canRotate = True
            for i in range(len(self.form)):
                for j in range(len(self.form)):
                    if new_form[i][j] == 1:
                        new_x = self.x + j*self.block_size + shift[0]
                        new_y = self.y + i*self.block_size + shift[1]
                        if not (self.coord[0] <= new_x <= self.coord[2]-self.block_size and self.coord[1] <= new_y <= self.coord[3]-self.block_size) or table[(new_y-self.coord[1])//self.block_size][(new_x-self.coord[0])//self.block_size] == 1:
                            canRotate = False
            if canRotate:
                self.x += shift[0]
                self.y += shift[1]
                self.form = new_form
                self.nextRotate = 5
                return
    def check(self, dx, dy, table, colorTable):
        for i in range(len(self.form)):
            for j in range(len(self.form)):
                if self.form[i][j] == 1:
                    new_x = self.x + dx + j*self.block_size
                    new_y = self.y + dy + i*self.block_size
                    if not (self.coord[0] <= new_x <= self.coord[2]-self.block_size and self.coord[1] <= new_y <= self.coord[3]-self.block_size) or table[(new_y-self.coord[1])//self.block_size][(new_x-self.coord[0])//self.block_size] == 1:
                        return False
        return True
    def move(self, dx, dy, forced, table, colorTable):
        if dx != 0:
            self.nextMovex = 2
        if self.check(dx, dy, table, colorTable):
            self.x += dx
            self.y += dy
        if dy > 0:
            self.nextMovey = 0
            touchesBottom = False
            for i in range(len(self.form)):
                for j in range(len(self.form)):
                    if self.form[i][j] == 1:
                        x = self.x + j*self.block_size
                        y = self.y + i*self.block_size
                        if y >= self.coord[3] - self.block_size or table[(y-self.coord[1])//self.block_size+1][(x-self.coord[0])//self.block_size] == 1:
                            touchesBottom = True
            if touchesBottom:
                if self.deleteDelay == -1:
                    self.deleteDelay = 5
                else:
                    self.deleteDelay -= 1
                if self.deleteDelay == 0 or forced:
                    self.deleteDelay = -1
                    return self.spawn(forced, table, colorTable)
        return True
    def spawn(self, forced, table, colorTable):
        for i in range(len(self.form)):
            for j in range(len(self.form)):
                if self.form[i][j] == 1:                        
                    table[(self.y-self.coord[1])//self.block_size+i][(self.x-self.coord[0])//self.block_size+j] = 1
                    colorTable[(self.y-self.coord[1])//self.block_size+i][(self.x-self.coord[0])//self.block_size+j] = self.color
        return False
