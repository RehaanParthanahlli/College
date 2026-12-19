
import pygame as pyg
from sys import exit

# --------------------------------------------------
# INITIALIZATION
# --------------------------------------------------

# Initializes all imported Pygame modules.
pyg.init()

# Window dimensions measured in pixels.
WINDOW_WIDTH = 512
WINDOW_HEIGHT = 512

# Creates the game window.
window = pyg.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))

# Sets the window title.
pyg.display.set_caption("Megaman")

# Clock controls the frame rate and calculates frame time.
clock = pyg.time.Clock()

# --------------------------------------------------
# GAME VARIABLES
# --------------------------------------------------

running = True

# Delta time represents the time taken by the previous frame.
# Dividing milliseconds by 1000 converts it into seconds.
dt = 0

# Movement speeds are measured in pixels per second.
PLAYER_SPEED = 300

# Jump speed represents the initial upward velocity.
# Negative velocity moves the player upwards.
JUMP_SPEED = -600

# Gravity represents the rate at which downward velocity increases.
GRAVITY = 1500

# Maximum falling speed prevents excessive downward acceleration.
MAX_FALL_SPEED = 900

# Defines the vertical position of the ground.
GROUND_Y = 400

# --------------------------------------------------
# ASSET LOADING
# --------------------------------------------------

# Loads image assets from the project directory.
bgimg = pyg.image.load(
    "3/2_AIML/background.png"
).convert()

plyrimg = pyg.image.load(
    "3/2_AIML/megaman-left-walk0.png"
).convert_alpha()

# Resizes the player image to the desired dimensions.
plyrimg = pyg.transform.scale(plyrimg, (42, 48))

# --------------------------------------------------
# DISPLAY SETUP
# --------------------------------------------------

# Sets the window icon using the player image.
pyg.display.set_icon(plyrimg)

# --------------------------------------------------
# GAME OBJECTS
# --------------------------------------------------

class Rectangle:

    def __init__(self, x, y, w, h):

        # Stores the rectangle's position and dimensions.
        self.x = x
        self.y = y
        self.w = w
        self.h = h


class Player(pyg.Rect):

    def __init__(self, rectangle):

        # Inherits Rect functionality for collision detection
        # and position manipulation.
        super().__init__(
            rectangle.x,
            rectangle.y,
            rectangle.w,
            rectangle.h
        )

        # Image used to visually represent the player.
        self.image = plyrimg

        # Stores the player's current vertical velocity.
        self.velocity_y = 0

        # Tracks whether the player is touching the ground.
        self.on_ground = False


# Initial player position and collision dimensions.
r = Rectangle(150, 150, 30, 40)
player = Player(r)

# --------------------------------------------------
# GAME UTILITY FUNCTIONS
# --------------------------------------------------

def draw():

    # Clears the previous frame before drawing new objects.
    window.fill((134, 217, 156))

    # Draws the background image at the top-left corner.
    window.blit(bgimg, (0, 0))


def draw_player(player):

    # Renders the player's image at its current position.
    window.blit(player.image, player.topleft)


# --------------------------------------------------
# PLAYER MOVEMENT FUNCTIONS
# --------------------------------------------------

def move_player(player, keys, dt):

    # Horizontal movement.
    # Multiplying speed by delta time makes movement
    # independent of the frame rate.

    if keys[pyg.K_a]:
        player.x -= PLAYER_SPEED * dt

    if keys[pyg.K_d]:
        player.x += PLAYER_SPEED * dt


def jump(player):

    # Jumping is allowed only when the player is on the ground.
    if player.on_ground:

        # Applies an initial upward velocity.
        player.velocity_y = JUMP_SPEED

        # Marks the player as airborne.
        player.on_ground = False


def apply_gravity(player, dt):

    # Gravity continuously increases the player's vertical velocity.
    # Positive velocity moves the player downwards.
    player.velocity_y += GRAVITY * dt

    # Restricts the maximum falling speed.
    player.velocity_y = min(
        player.velocity_y,
        MAX_FALL_SPEED
    )

    # Updates the player's vertical position using velocity.
    player.y += player.velocity_y * dt


def check_ground_collision(player):

    # Checks whether the player's bottom edge reaches the ground.
    if player.bottom >= GROUND_Y:

        # Places the player exactly on the ground.
        player.bottom = GROUND_Y

        # Stops vertical movement.
        player.velocity_y = 0

        # Allows the player to jump again.
        player.on_ground = True


def check_window_boundaries(player):

    # Keeps the player completely inside the game window.
    player.clamp_ip(window.get_rect())


# --------------------------------------------------
# MAIN GAME LOOP
# --------------------------------------------------

while running:

    # --------------------------------------------------
    # EVENT HANDLING
    # --------------------------------------------------

    # Processes events such as keyboard input and window closure.
    for event in pyg.event.get():

        if event.type == pyg.QUIT:
            running = False

        # KEYDOWN detects a fresh key press rather than
        # continuously checking whether a key is held.
        if event.type == pyg.KEYDOWN:

            # Allows jumping using W or the UP arrow key.
            if event.key in (pyg.K_w, pyg.K_UP):

                jump(player)

    # Stops executing the current frame if the window is closed.
    if not running:
        break

    # --------------------------------------------------
    # FRAME TIME
    # --------------------------------------------------

    # Calculates the time taken by the previous frame.
    # The game is limited to approximately 60 frames per second.
    dt = clock.tick(60) / 1000

    # --------------------------------------------------
    # PLAYER INPUT
    # --------------------------------------------------

    # Gets the current state of all keyboard keys.
    keys = pyg.key.get_pressed()

    # Handles continuous horizontal movement.
    move_player(player, keys, dt)

    # --------------------------------------------------
    # PHYSICS
    # --------------------------------------------------

    # Applies gravity and updates vertical position.
    apply_gravity(player, dt)

    # Checks whether the player has landed on the ground.
    check_ground_collision(player)

    # --------------------------------------------------
    # BOUNDARY CHECKS
    # --------------------------------------------------

    # Prevents the player from leaving the game window.
    check_window_boundaries(player)

    # --------------------------------------------------
    # DISPLAY UPDATE
    # --------------------------------------------------

    # Draws the background.
    draw()

    # Draws the player at the updated position.
    draw_player(player)

    # Updates everything displayed during the current frame.
    pyg.display.update()


# --------------------------------------------------
# GAME SHUTDOWN
# --------------------------------------------------

# Releases Pygame resources and terminates the program.
pyg.quit()

# Exits the Python program.
exit()
