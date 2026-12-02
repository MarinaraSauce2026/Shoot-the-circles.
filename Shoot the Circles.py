import pygame
import random
import sys 

#---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
points=0
#random color
col=random.randint(0,255)
col2=random.randint(0,255)
col3=random.randint(0,255)
#normal enemy
class BaseEnemy(pygame.sprite.Sprite):
    def __init__(self,x,y,radius=25,color=None,speed=3):
        super().__init__()
        if color is None:
            color=(
                random.randint(0,255),
                random.randint(0,255),
                random.randint(0,255),
            )

        self.image=pygame.Surface((radius*2,radius*2),pygame.SRCALPHA)#surface
        pygame.draw.circle(self.image,color,(radius,radius),radius) #drawing code

        self.rect=self.image.get_rect()

        self.rect.centerx=x
        self.rect.centery=y
        self.speed=speed

    def update(self):
        self.rect.centery+=self.speed #moves down
        if self.rect.centery >= 600:
            self.kill() #point where enemy gets deleted

#main blueprint for other two enemy types
#fast enemy
class FastEnemy(BaseEnemy):
    def __init__(self,x,y):
          super().__init__(x,y,radius=20,color=None,speed=3)


class BigEnemy(BaseEnemy):
    def __init__(self,x,y):
        super().__init__(x,y,radius=40,color=None,speed=2)

        self.points=4
        self.health=10

    def update(self):
        global points

        BaseEnemy.update(self)
        if not self.alive():
            return
        bullets_hit=pygame.sprite.spritecollide(self,bullet_group,True)
        self.health-=len(bullets_hit)
        if self.health <=0:
            points+=self.points
            self.kill()
            
        

#Bullet sprite code:
class Bullet(pygame.sprite.Sprite):
    def __init__(self,x,y):
        super().__init__()

        self.image=pygame.Surface((5,10))
        self.image.fill("#ffff00")
        self.rect=self.image.get_rect()

        self.rect.centerx=x
        self.rect.centery=y
        self.speed=-8
    def update(self):
        self.rect.centery += self.speed
        if self.rect.centery <=0:
            self.kill()


#Main Code
#------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

pygame.init()

screen=pygame.display.set_mode((800,600))
pygame.display.set_caption("Shoot the circles")
clock=pygame.time.Clock()
font=pygame.font.SysFont(None,50)

#player
player=pygame.Rect(0,0,25,25)
player.center=(400,300)
pspeed=8

#customevents
BaseEvent=pygame.USEREVENT + 1
pygame.time.set_timer(BaseEvent,1500)

FastEvent=pygame.USEREVENT + 2
pygame.time.set_timer(FastEvent,2500)

Bigenemyevent=pygame.USEREVENT + 3
pygame.time.set_timer(Bigenemyevent,6000)

#groups
bandfgroup=pygame.sprite.Group()
big_group=pygame.sprite.Group()
bullet_group=pygame.sprite.Group()

text2=font.render("Shoot The Circles",True,("#00FFFF"))
text3=font.render("Press 'SPACE' to play",True,"#00FFFF")
Titlerect=text2.get_rect()
Titlerect.inflate_ip(40,24)
Titlerect.center=(400,100)
guiderect=text3.get_rect()
guiderect.inflate_ip(40,24)
guiderect.center=(400,300)
tspeed=3
target_y=200

state="Menu"
#__________________________________________________________________________________________________________________________________________
#state Menu
while state == "Menu":

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                state="Game"

    screen.fill("#800080")
    if Titlerect.centery < target_y:
        Titlerect.centery=min(target_y,Titlerect.centery + tspeed)
    if Titlerect.centery >= target_y:
        pygame.draw.rect(screen,pygame.Color("#4C0763FF"),guiderect)
        screen.blit(text3,text3.get_rect(center=guiderect.center))
    pygame.draw.rect(screen,pygame.Color("#4C0763FF"),Titlerect)
    screen.blit(text2,text2.get_rect(center=Titlerect.center))
   

    clock.tick(60)
    pygame.display.flip()

#________________________________________________________________________________________________________________________________________

    


#state Game
while state == "Game":
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                new_bullet=Bullet(player.centerx,player.centery)
                bullet_group.add(new_bullet)
        if event.type == BaseEvent:
            x=random.randint(0,800)
            new_enemy=BaseEnemy(x,50)
            bandfgroup.add(new_enemy)
        if event.type == FastEvent:
            x=random.randint(0,800)
            new_enemy=FastEnemy(x,-10)
            bandfgroup.add(new_enemy)
        if event.type == Bigenemyevent:
            x=random.randint(0,800)
            new_enemy=BigEnemy(x,-10)
            big_group.add(new_enemy)


    hits=pygame.sprite.groupcollide(bandfgroup,bullet_group,True,True)
    for hit in hits:
        points += 1

    keys=pygame.key.get_pressed()
    if keys[pygame.K_w]:
     player.y-=pspeed
    if keys[pygame.K_a]:
     player.x-=pspeed
    if keys[pygame.K_s]:
     player.y+=pspeed
    if keys[pygame.K_d]:
     player.x+=pspeed
    player.clamp_ip(screen.get_rect())
    #drawings and blits:

    screen.fill("#000000")
    text=font.render(f"{points}",True,"#FFFFFF")
    screen.blit(text,(0,0))
    bullet_group.update()
    bullet_group.draw(screen)

    bandfgroup.update()
    bandfgroup.draw(screen)
    big_group.update()
    big_group.draw(screen)

    pygame.draw.rect(screen,("#00ff00"),player)

    pygame.display.flip()
    clock.tick(60)
#______________________________________________________________________________________________________________________________________________________












