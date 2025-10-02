import pygame as pg
import sys
from pygame.color import THECOLORS

pg.init()
sc = pg.display.set_mode((600,500))
pg.display.set_caption("Снежок")
sc.fill((127, 255,212))

while True:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            pg.quit()
            sys.exit()
    pg.draw.circle(sc,(250,250,250),(375,400),50 )
    pg.draw.circle(sc, (250,250 ,250 ), (375, 330 ,), 30)
    pg.draw.circle(sc, (250, 250, 250), (375, 285), 20)
    pg.draw.circle(sc, (0, 0, 0), (370, 280), 1)
    pg.draw.circle(sc, (0, 0, 0), (385, 280), 1)
    pg.draw.circle(sc, (0, 0, 0), (377,315), 3)
    pg.draw.circle(sc, (0, 0, 0), (377, 335), 3)
    pg.draw.circle(sc, (0, 0, 0), (377, 355), 3)
    pg.draw.circle(sc, (0, 0, 0), (377, 375), 3)
    pg.draw.circle(sc, (0, 0, 0), (377, 397), 3)



    font = pg.font.SysFont("courienew", 40)
    text = font.render(("Снежок"),True, THECOLORS ["pink"])
    sc.blit(text, (50 , 360))
    text_x = sc

    pg.display.update()

quit()