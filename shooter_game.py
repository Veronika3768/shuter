#Создай собственный Шутер!
from classes import Player,Enemy,lost,metiorit
from pygame import *
from random import *
from time import time as tm
win = display.set_mode((700,500))
backround = transform.scale(image.load('galaxy.jpg'),(700,500))
display.set_caption('space oddity')
f = True
k = True
st = True 
st2 = 0
display.update()
clock = time.Clock()


mixer.init()
mixer.music.load('space.ogg')
mixer.music.play()
mixer.music.set_volume(0.05)

font.init()
font1 = font.Font(None,60)

C:\Program Files\Algoritmika\vscode\data\extensions\algoritmika.algopython-20251111.203400.0\data\student\70092843\657891\asteroid.png
pl1 = Player('rocket.png',350,390,10,win,(80,100))
r = 0
m2 = sprite.Group()
for i in range(1,4):
    met = metiorit('asteroid.png',randint(3,200*i),-120,3,win,(80,80))
    met.start_point = r
    r += 150
    met.end_point = 250*i
    m2.add(met)


counter_total = 0
pl1.lost = 0
monsters = sprite.Group()
for i in range(5):
    m = Enemy('ufo.png',randint(3,650),randint(-140,-10),randint(1,3),win,(110,70))
    monsters.add(m)
    m.createcounter(pl1)
ptlii = sprite.Group
t4 = tm()
while f:
    for i in event.get():
        if i.type == QUIT:
            f = False
    if k == True:
        backround = transform.scale(image.load('galaxy.jpg'),(700,500))
        counter = sprite.groupcollide(monsters,pl1.pylii,True,True)
        counter_total += len(counter)
        lostimage = font1.render('пропущено ' + str(pl1.lost) , 1,(229, 218, 228))
        kill = font1.render('подбито ' + str(counter_total) , 1,(229, 218, 228))
        print(pl1.lost)
        win.blit(backround,(0,0)) 
        win.blit(lostimage,(220,15))  
        win.blit(kill,(250,55))
        for i in range(len(counter)):
            m = Enemy('ufo.png',randint(3,650),randint(-140,-10),randint(1,3),win,(110,70))
            monsters.add(m)
            m.createcounter(pl1)
        m2.update()
        pl1.blitpl()
        pl1.update()
        monsters.update()
        if st:
            t3 = tm()
            if t3 - t4 >= 0.5:
                t4 = tm()
                if pl1.fire() :
                    st2 += 1
                    if st2 >= 7:
                        t1 = tm()
                        st = False
        else:
            losst = font1.render('перезарядка',True,(224, 70, 49))
            win.blit(losst,(150,150))
            t2 = tm()
            if t2 - t1 >= 3:
                st = True
                st2 = 0
        if pl1.lost == 3 and sprite.spritecollide(pl1,monsters,False):
            k = False
            losst = font1.render('Вы проиграли',True,(224, 70, 49))
            win.blit(losst,(150,150))
        if counter_total >= 10:
            k = False
            losst = font1.render('Вы выйграли',True,(224, 70, 49))
            win.blit(losst,(150,150))
        if sprite.spritecollide(pl1,m2,False):
            k = False
            losst = font1.render('Вы проиграли',True,(224, 70, 49))
            win.blit(losst,(150,150))
    pl1.pylii.update()
    clock.tick(60)
    display.update()