import pygame, pyautogui, random
pygame.init()
width, height= 600, 600
bg= pygame.display.set_mode((width, height))
pygame.display.set_caption("oops")
circles=[]
class Circle():
    def __init__(self, x, y, r, c):
        self.xp=x
        self.yp=y
        self.r=r
        self.c=c
    def draw(self):
        pygame.draw.circle(bg, self.c, (self.xp, self.yp), self.r)
    def grow(self):
        self.r+=10
        pygame.draw.circle(bg, self.c, (self.xp, self.yp), self.r)
#red=Circle(100, 100, 150, "red")
# count=1
# while count<15:
#     count+1
#     red.draw()
#     pygame.display.update()

clrs=["red", "blue", "green", "yellow", "purple", "orange"]
hues=["white", "gray", "pink", "cyan", "brown", "light sea green"]
while True:
    for i in pygame.event.get():
        print (i)
        if i.type==pygame.QUIT:
            pygame.quit()
        if i.type==pygame.MOUSEBUTTONDOWN:
            red=Circle(300, 300, 10, random.choice(clrs))
            circles.append(red)
            for r in circles:
                r.draw()
        if i.type==pygame.MOUSEBUTTONUP:
            for r in circles:
                r.grow()

        if i.type==pygame.MOUSEMOTION:
             r=Circle(i.pos[0], i.pos[1], 5, random.choice(hues))
             r.draw()
        pygame.display.update()