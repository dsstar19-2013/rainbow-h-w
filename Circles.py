import pgzrun
from random import randint

WIDTH=600
HEIGHT=600

TITLE = "CIRCLES"

colours = ["red","orange","yellow","green","blue","indigo","violet"]

def draw():
    center = (WIDTH//2, HEIGHT//2)
    radius = 250
    for colour in colours:
        screen.draw.filled_circle(center, radius, colour )
        radius -=30
        screen.draw.filled_rect(Rect(0,300, 600,300), "black")
     


pgzrun.go()
        
  