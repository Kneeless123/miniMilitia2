from map import *

class Player(Map):
    def __init__(self, w, h, mv, gvt, acc):
        self.width = w
        self.height = h
        self.MaxVel = mv
        self.yvel = 0
        self.xvel = 0
        self.g = gvt
        self.x = 1000
        self.y = 0
        self.bDelay = 0
        self.hDelay = 0
        self.a = acc
        self.hp = 100
        self.boost = 100
        self.right = True
        self.idle = False
        self.falling = False
        self.ammo = 20
        self.bulletDelay = 0
        self.reloading = False
        self.f = 0
        self.bullets = []
        self.animation = {
            "idle": [
                pygame.image.load("Sprites/frame00.png").convert_alpha(),
                pygame.image.load("Sprites/frame10.png").convert_alpha(),
                pygame.image.load("Sprites/frame61.png").convert_alpha(),
                pygame.image.load("Sprites/frame62.png").convert_alpha(),
            ],
            "right": [
                pygame.image.load(f"Sprites/frame2{i}.png").convert_alpha()
                for i in range(10)
            ],
            "left": [
                pygame.image.load(f"Sprites/frame4{i}.png").convert_alpha()
                for i in range(10)
            ]
        }

    def anim(self):
        while True:
            if self.y - self.yval(self.x) > 10 :
                if self.right:
                    self.screen.blit(self.animation["idle"][2], (self.SCREEN_WIDTH/2 - 60, self.SCREEN_HEIGHT/2 - 60))
                elif not self.right:
                    self.screen.blit(self.animation["idle"][3], (self.SCREEN_WIDTH/2 - 60, self.SCREEN_HEIGHT/2 - 60))
            elif self.xvel == 0:
                if self.right:
                    self.screen.blit(self.animation["idle"][0], (self.SCREEN_WIDTH/2 - 60, self.SCREEN_HEIGHT/2 - 60))
                elif not self.right:
                    self.screen.blit(self.animation["idle"][1], (self.SCREEN_WIDTH/2 - 60, self.SCREEN_HEIGHT/2 - 60))
            else:
                if self.right:
                    self.screen.blit(self.animation["right"][int(self.f/2%10)], (self.SCREEN_WIDTH/2 - 60, self.SCREEN_HEIGHT/2 - 60))
                elif not self.right:
                    self.screen.blit(self.animation["left"][int(self.f/2%10)], (self.SCREEN_WIDTH/2 - 60, self.SCREEN_HEIGHT/2 - 60))

    def update(self, keys):
        if keys[pygame.K_s] and self.boost > 0:
            self.yvel += self.a
            self.yvel = min(self.MaxVel, self.yvel)
            self.boost -= 0.5
            self.boost = max(0, self.boost)
            self.bDelay = 0
            self.falling = False

        else:
            self.yvel -= self.g
            self.yvel = max(self.yvel, -15*self.MaxVel)
            self.bDelay += 1
            self.falling = True

        if keys[pygame.K_a]:
            self.xvel -= self.a
            self.xvel = max(self.xvel, -self.MaxVel)
            self.right = False

        if keys[pygame.K_x]:
            self.xvel += self.a
            self.xvel = min(self.xvel, self.MaxVel)
            self.right = True
        
        if not keys[pygame.K_a] and not keys[pygame.K_x]:
            self.xvel = 0
            if self.yvel == 0:
                self.idle = True

        if keys[pygame.K_z]:
            self.yvel -= self.a
            self.yvel = max(self.yvel, -5*self.MaxVel)

        if self.bDelay > 150:
            self.boost += 1
            self.boost = min(100, self.boost)
        if self.hDelay > 300 or True:
            self.hp += 0.25
            if self.hp > 100:
                self.hp = 0

        self.x += self.xvel
        self.y += self.yvel
        self.bDelay += 1
        if self.reloading:
            self.bulletDelay +=1
            if self.bulletDelay > 60:
                self.reloading = False
                self.ammo = 20
                self.bulletDelay = 0

        if self.x < self.width:
            self.x = self.width
        if self.x > self.limits:
            self.x = self.limits
        if self.y < self.yval(self.x):
            self.y = self.yval(self.x)
            if not keys[pygame.K_s]:
                self.yvel = 0
                self.falling = False

    def camera(self, players):
        self.screen.fill((50,100,200))
        self.update(pygame.key.get_pressed())
        self.drawMap(self.x - self.SCREEN_WIDTH - self.width/2, self.y - self.SCREEN_HEIGHT/2 + 15, players)

        pygame.draw.rect(self.screen, (100, 100 , 100), (20, 20, 120, 70), border_radius=10)
        pygame.draw.rect(self.screen, (20, 20, 20), (20, 20, 120, 70), 2, 10)

        pygame.draw.rect(self.screen,(200, 200, 200) , (28, 28, 104, 14), border_radius=2)
        pygame.draw.rect(self.screen,(200-self.hp*2, self.hp*1.5, 15) , (30, 30, self.hp, 10))
        pygame.draw.rect(self.screen,(0, 0, 0) , (28, 28, 104, 14), 2, 2)
        pygame.draw.rect(self.screen,(200, 200, 200) , (28, 48, 104, 14), border_radius=2)
        pygame.draw.rect(self.screen, (10, 70, 200), (30, 50, self.boost, 10))
        pygame.draw.rect(self.screen,(0, 0, 0) , (28, 48, 104, 14), 2, 2)

        for b in range(0, self.ammo):
            if b > self.ammo:
                pygame.draw.rect(self.screen, (200, 200, 200), (30 + b*100/20, 70, 100/40, 10))
            else:
                pygame.draw.rect(self.screen, (200, 200, 20), (30 + b*100/20, 70, 100/40, 10))

        pygame.display.flip()

class Bullet:
    vel = 10

    def __init__(self, fx, fy, xvl, yvl):
        self.fx = fx
        self.fy = fy
        self.xvelocity = xvl * self.vel
        self.yvelocity = yvl * self.vel
        self.angle = math.degrees(math.atan(self.fy/self.fx))

    def draw(self, screen):
        self.fx += self.xvelocity
        self.fy += self.yvelocity
        pygame.draw.rect(screen, (200, 0, 0), (self.fx, GameObject.SCREEN_HEIGHT - self.fy, 8, 8))