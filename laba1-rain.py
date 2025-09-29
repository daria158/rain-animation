import pygame as pg
from random import randint

pg.init()

WIDTH, HEIGHT = 800, 600
FPS = 100

screen = pg.display.set_mode((WIDTH, HEIGHT))
clock = pg.time.Clock()

class Drop:
    def __init__(self):
        self.px, self.py = randint(0, WIDTH), randint(0, HEIGHT)
        self.size = randint(1, 5)
        self.color = ('violet')

    def update(self):
        self.py += self.size * 2

        if self.py > HEIGHT:
            self.py = randint(-HEIGHT, 0)

    def draw(self):
        pg.draw.line(screen, self.color, (self.px, self.py), (self.px, self.py + self.size * 5), 3)

rain = []

for _ in range(1000):
    rain.append(Drop())

play = True
while play:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            play = False

    for drop in rain: drop.update()

    screen.fill('white')
    for drop in rain: drop.draw()
    
    pg.display.update()
    clock.tick(FPS)
    
pg.quit()
