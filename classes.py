from pygame import *
from random import *
from time import *
class Spritek (sprite.Sprite):
    def __init__(self,pl_image,pl_x,pl_y,pl_speed,win,siz):
        super().__init__()
        self.pl_image = transform.scale(image.load(pl_image),siz)
        self.rect = self.pl_image.get_rect()
        self.rect.x = pl_x
        self.rect.y = pl_y
        self.pl_speed = pl_speed
        self.win = win
    def blitpl(self):
        self.win.blit(self.pl_image,(self.rect.x , self.rect.y))
class Player(Spritek):
    pylii = sprite.Group()
    def update(self):
        keys_pressed = key.get_pressed()
        if keys_pressed[K_w] and  self.rect.y >= 3:
            self.rect.y -=self.pl_speed
        if keys_pressed[K_s] and  self.rect.y <= 400:
            self.rect.y +=self.pl_speed
        if keys_pressed[K_a] and  self.rect.x >= 0:
            self.rect.x -=self.pl_speed
        if keys_pressed[K_d] and  self.rect.x <= 600:
            self.rect.x +=self.pl_speed
        self.blitpl()
    def fire(self):
        Sprite_center_x = self.rect.centerx
        Sprite_top = self.rect.top
        keys_pressed = key.get_pressed()
        if  keys_pressed[K_SPACE]:
            pyli = Bullit('bullet.png',Sprite_center_x,Sprite_top,7,self.win,(15,30))
            self.pylii.add(pyli)
            return True
        return False


lost = 0   
class Enemy(Spritek):
    def createcounter(self,player):
        self.player = player
    def update(self):
        global lost
        self.rect.y += self.pl_speed
        self.blitpl()
        if self.rect.y > 700:
            self.player.lost += 1
            self.rect.y = randint(-140,-10)
            self.rect.x = randint(3,650)

class Bullit(Spritek):
    def update(self):
        if self.rect.y > 0:
            self.rect.y -= self.pl_speed
            self.blitpl()
        else:
            self.kill()

class metiorit(Spritek):
    start_point = None
    end_point = None
    def update(self):
        self.rect.y += self.pl_speed
        self.blitpl()
        if self.rect.y > 700:
            self.rect.y = randint(-140,-10)
            self.rect.x = randint(self.start_point,self.end_point)  