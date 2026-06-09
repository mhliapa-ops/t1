#Create your own shooter

from pygame import *
from random import *

init()

f = 0

my_font = font.SysFont('Arial', 36)

class draw(sprite.Sprite) :
    def __init__(self, image1, x, y) : 
        super().__init__()
        self.image1 = transform.scale(image.load("rocket.png"), (100, 100))
        self.rect = self.image1.get_rect()
        self.rect.x = x
        self.rect.y = y 

    def virtual(self) : 
        window.blit(self.image1, (self.rect.x, self.rect.y))

    def button(self) : 
        key1 = key.get_pressed()
        
        if key1[K_RIGHT] and self.rect.x <= 600: 
            self.rect.x+=10
        if key1[K_LEFT] and self.rect.x >= 0 : 
            self.rect.x-=10

class x1(sprite.Sprite) : 
    def __init__(self, image1, x, y) : 
        super().__init__()
        self.image1 = transform.scale(image.load(image1), (100, 100))
        self.rect = self.image1.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.speed = randint(1, 4)

    def virtual(self) : 
        window.blit(self.image1, (self.rect.x, self.rect.y))

    def x2(self) : 
        global f
        self.rect.y+=self.speed
        if(self.rect.y >= 500) : 
            self.rect.y = 0
            self.speed = randint(1, 4)
            self.rect.x = randint(100, 600)
            f+=1

class bullet(sprite.Sprite) : 
    def __init__(self, image1, sprite) : 
        super().__init__()
        self.image1 = transform.scale(image.load(image1), (40, 40))
        self.rect = self.image1.get_rect()
        self.rect.x = sprite.rect.x + 30
        self.rect.y = 400
        self.speed = 4

    def virtual(self) : 
        window.blit(self.image1, (self.rect.x, self.rect.y))

    def fire(self) : 
        self.rect.y-=self.speed
        if(self.rect.y <= 0) : 
            return True

    def update(self): 
        self.rect.y -= self.speed
        #if self.rect.bottom <= 0: 
            #self.kill()


window = display.set_mode((700, 500))

enemies = list()

enemies = sprite.Group()

for i in range(5) : 
    enemy = x1("image.png", randint(100, 600), 0)
    #enemies.append(enemy)
    enemies.add(enemy)


background = transform.scale(image.load("galaxy.jpg"), (700, 500))

player = draw("rocket.png", 200, 400)

clock = time.Clock()

mixer.init()
mixer.music.load("space.ogg")
mixer.music.play()

x = list()

bullets = sprite.Group()

game = True

g = 0

x6 = time.get_ticks()

while game : 

    window.blit(background, (0, 0))
    text_surface = my_font.render(f"Hello!, {f}", True, (255, 255, 255))
    window.blit(text_surface, (100, 100))
    player.virtual()
    player.button()

    '''for i in range(len(enemies)) : 
        enemies[i].virtual()
        enemies[i].x2() '''

    for enemy in enemies : 
        enemy.virtual()
        enemy.x2()

    key1 = key.get_pressed()
        
    if key1[K_SPACE] and time.get_ticks() - x6 >= 500 : 
        new_bullet = bullet("bullet.png", player)
        #x.append(new_bullet)
        bullets.add(new_bullet)
        x6 = time.get_ticks()

    '''for i in range(len(x)) : 
        x[i].virtual()

    for i in range(len(x)) : 
        if x[i].fire() == True : 
            del x[i]
            break '''
        
        
    hits = sprite.groupcollide(bullets, enemies, True, True)

    
    x4 = len(enemies)
    while x4 < 5 : 
        enemy = x1("image.png", randint(100, 600), 0)
        enemies.add(enemy)
        x4 = x4 + 1
    '''hits = False
    x4 = 0
    for enemy in enemies : 
        for b in bullets : 
            if enemy.rect.colliderect(b) : 
                hits = True
                break
        if hits == True : 
            break
        x4 = x4 + 1
    
    if hits == True : 
        print(enemies)
        print(1) '''

    '''if hits : 
        print(1)
        print(hits)
        for enemy_list in hits.values():
           enemy = enemy_list[0]
           enemy.rect.y = 0
           enemy.rect.x = randint(100, 600)
           enemy.speed = randint(1, 4)
           break
        for bullet_obj, enemy_list in hits.items():
            # move bullet to top (or reset it)
            bullet_obj.rect.y = -100

            # handle enemy
            enemy = enemy_list[0]
            enemy.rect.y = 0
            enemy.rect.x = randint(100, 600)
            enemy.speed = randint(1, 4)
            break '''
    

    #bullets.update()
    
    for b in bullets:
        b.virtual()
        b.update()
        
        

    for e in event.get() : 
        if e.type == QUIT : 
            game = False

    display.update()
    clock.tick(60)











    
