import pygame as pyg

# To terminate the entire program when game event is to exit
from sys import exit
import os
# pyg is a class and we are setting up the default config using a init() method defined in the class pyg
pyg.init()

# Game window variables
WINDOW_HEIGHT = 512
WINDOW_WIDTH = 512

#Jump cooldown
cooldown = 12

# Control variables
running = True
dt = 0 # delta time

# Load images
# curr_dir = os.getcwd()
bgimg = pyg.image.load("3/AIML/background.png") # or bgimg = pyg.image.load(os.path.join(curr_dir,"background.png"))
plyrimg = pyg.image.load("3/AIML/megaman-left-walk0.png")
plyrimg = pyg.transform.scale(plyrimg,(42,48))

# we create a client/object of the pyg class which has a data member/another class display and it has a method to define the displays size/res
window = pyg.display.set_mode((WINDOW_WIDTH,WINDOW_HEIGHT))
pyg.display.set_icon(plyrimg)
# print(window)
# Window Caption
pyg.display.set_caption("MindLuster Pygame Tutorials Script")

# Setting up a fixed refresh rate
clock = pyg.time.Clock()

# game utilities functions
def draw(input):
    window.fill(input)
    window.blit(bgimg,(0,0))
class Rectangle:
    def __init__(self,x,y,w,h):
        self.x = x
        self.y = y
        self.w = w
        self.h = h
r = Rectangle(150,150,30,40)
class Player(pyg.Rect):
    def __init__(self,r):
        pyg.Rect.__init__(self,r.x,r.y,r.w,r.h)
        self.image = plyrimg
def drawRect(r):
    player =  Player(r)# player = pyg.vector2(x,y)
    #pyg.draw.rect(window,"#5e4545",player) # for circle pyg.draw.circle(window,color,Rect obj/Vector obj,radius)
    window.blit(player.image,(r.x,r.y))
# For visualizing that the window is created; temporary code
"""
while True:
    pass
"""
while running:
    for event in pyg.event.get():
        if event.type == pyg.QUIT:
            running = False
    draw((134, 217, 156)) # or draw("Green") or draw("#86d99c")
    drawRect(r)
    """if event.type == pyg.KEYDOWN:
        if event.key in (pyg.k_UP,pyg.k_w):
            r.y -= 300"""
    # Get input
    keys = pyg.key.get_pressed()
    #if keys[pyg.K_w] or keys[pyg.K_UP] and (r.y - 300*dt) >= 0:
    if cooldown>0:
        if keys[pyg.K_w] or keys[pyg.K_UP]:
                r.y -= 600 * dt
                if r.y<0:
                    #r.y += 300 * dt
                    r.y = -5
                cooldown -= 100*dt
    """if keys[pyg.K_s]:
        r.y += 300 * dt"""
    if keys[pyg.K_a]:
        r.x -= 300 * dt
    if keys[pyg.K_d]:
        r.x += 300 * dt
    """    if r.x >514:
        r.x = 0
    if r.x <-2:
        r.x = 512
    if r.y >514:
        r.y = 0
    if r.y <-2:
        r.y = 512"""
    if r.y < 200:
        r.y += 180*dt
    if cooldown <=0:
        cooldown += 100*dt
    pyg.display.update() # without updating the display the color or any changes wont be updated on the screen/window
    clock.tick(60)
    # Increase the delta time
    dt = clock.tick(60) / 1000
print("Quit option clicked!")
pyg.quit()
exit()