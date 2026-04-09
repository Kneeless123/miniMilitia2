from GameObject import *

class Map(GameObject):
    limits = 10000
    step = 1

    def yval(self, x):
        x = math.floor(x/Map.step)*Map.step
        if x < 0 or x > self.limits:
            return 2000
        return math.floor((max(0, 700*math.sin(x/4000 - 0.1) + 21*math.sin(x/49) + 57*math.sin(x/107) + 75*math.sin(x/245) + 33*math.sin(x/670)) + 10*math.sin(x/50) + 10)/self.step)*self.step + 50

    def drawMap(self, x, y, players):
        for i in range(int(x + self.SCREEN_WIDTH/2 + 20), int(x+self.SCREEN_WIDTH*3/2 - 20), int(self.step)):
            h = self.yval(i) - y
            pygame.draw.rect(self.screen, (10,100,30), (i - x - self.SCREEN_WIDTH/2, self.SCREEN_HEIGHT - h , self.step, h))
        for p in players:
            pygame.draw.rect(self.screen, (200, 0, 0),(p[0] - self.x,self.SCREEN_HEIGHT - p[1] + self.y, 10, 20))


# if __name__ + "__main__":
#     m = Map()
#     for i in range(0, Map.limits, 1200):
#         m.drawMap(0, 0)
#         pygame.display.flip()
#         time.sleep(0.1)