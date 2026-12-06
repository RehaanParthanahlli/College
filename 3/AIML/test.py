import pygame as pyg

# To terminate the entire program when game event is to exit
from sys import exit

# pyg is a class and we are setting up the default config using a init() method defined in the class pyg
pyg.init()

# Game window variables
WINDOW_HEIGHT = 512
WINDOW_WIDTH = 512

# we create a client/object of the pyg class which has a data member/another class display and it has a method to define the displays size/res
window = pyg.display.set_mode((WINDOW_WIDTH,WINDOW_HEIGHT))

# For visualizing that the window is created; temporary code
"""
while True:
    pass
"""

while True:
    for event in pyg.event.get():
        if event.type == pyg.QUIT:
            print("Quit option clicked!")
            pyg.quit()
            exit()