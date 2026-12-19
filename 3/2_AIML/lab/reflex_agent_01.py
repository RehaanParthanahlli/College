
import random
import sys
import pygame

# Settings
GRID = 8
CELL = 100

pygame.init()
screen = pygame.display.set_mode((GRID * CELL, GRID * CELL))
pygame.display.set_caption("Vacuum Cleaner Agent")
clock = pygame.time.Clock()

# Environment: True = Dirty, False = Clean
world = [[False for _ in range(GRID)] for _ in range(GRID)]
for _ in range(int(GRID * GRID * 0.8)):
    world[random.randrange(GRID)][random.randrange(GRID)] = True
# Possible movements
MOVES = {
    "Up": (-1, 0),
    "Down": (1, 0),
    "Left": (0, -1),
    "Right": (0, 1)
}

def get_percept():
    """Sense the agent's current cell."""
    r, c = pos
    return (pos, "Dirty" if world[r][c] else "Clean")

def reflex_agent(percept):
    """Dirty -> Suck, otherwise move randomly."""
    (r, c), status = percept

    if status == "Dirty":
        return "Suck"

    legal = [
        m for m, (dr, dc) in MOVES.items()
        if 0 <= r + dr < GRID and 0 <= c + dc < GRID
    ]

    return random.choice(legal)

def apply_action(action):
    """Clean the cell or move the agent."""
    global pos
    # Looks for pos value from global scope
    r, c = pos

    if action == "Suck":
        world[r][c] = False
    else:
        dr, dc = MOVES[action]
        pos = (r + dr, c + dc)

def draw():
    screen.fill((255, 255, 255))

    for r in range(GRID):
        for c in range(GRID):
            rect = pygame.Rect(
                c * CELL, r * CELL, CELL, CELL
            )

            colour = (
                (150, 105, 60) # Brown
                if world[r][c]
                else (225, 240, 230) # Green
            )

            pygame.draw.rect(screen, colour, rect)
            pygame.draw.rect(screen, (150, 150, 160), rect, 2) # Border

    # Draw the vacuum agent
    r, c = pos
    pygame.draw.circle(
        screen,
        (231, 111, 81),
        (c * CELL + 50, r * CELL + 50),
        30
    )

    pygame.display.flip()

# Agent position
pos = (random.randrange(GRID), random.randrange(GRID))

# Performance counters
steps = cleaned = moves = 0
done = False

while True:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    if not done:

        # 1. Perceive
        percept = get_percept()
        # Eg, ((r,c),"Dirty" or "Clean")

        # 2. Decide
        action = reflex_agent(percept)
        # Eg, "Suck" or (x,y)

        # 3. Act
        apply_action(action)

        # Count performance
        steps += 1

        if action == "Suck":
            cleaned += 1
        else:
            moves += 1

        print(f"Step {steps}: {percept} -> {action}")

        dirty_left = sum(
            cell for row in world for cell in row
        )

        pygame.display.set_caption(
            f"Step {steps} cleaned {cleaned} "
            f"moves {moves} dirty left {dirty_left}"
        )

        # Stop when all cells are clean or limit is reached
        if dirty_left == 0 or steps >= 500:
            done = True

            print(
                f"Finished: {steps} steps, "
                f"{cleaned} cleaned, "
                f"{moves} moves, "
                f"{dirty_left} dirty left"
            )

    draw()
    clock.tick(3)
