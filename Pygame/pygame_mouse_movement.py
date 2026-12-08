# pygame template

import pygame
import math

pygame.init()

WIDTH = 640
HEIGHT = 480
SIZE = (WIDTH, HEIGHT)

screen = pygame.display.set_mode(SIZE)
clock = pygame.time.Clock()

# ---------------------------
# Initialize global variables

circle_x = 200
circle_y = 200
radius = 30
dragging = False

# ---------------------------

running = True
while running:
    # EVENT HANDLING
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
             x, y = event.pos
             a = circle_x - x
             b = circle_y - y
             distance = math.sqrt(a**2 + b**2)
             if distance < radius:
                dragging = True
        elif event.type == pygame.MOUSEBUTTONUP:
             dragging = False
        # elif event.type == pygame.MOUSEMOTION:
        #     print(event)

    # GAME STATE UPDATES
    # All game math and comparisons happen here
    mouse_x, mouse_y = pygame.mouse.get_pos()
    if dragging == True:
        circle_x = mouse_x
        circle_y = mouse_y
    

    # DRAWING
    screen.fill((255, 255, 255))  # always the first drawing command

    pygame.draw.circle(screen, (0, 0, 255), (circle_x, circle_y), 30)

    # Must be the last two lines
    # of the game loop
    pygame.display.flip()
    clock.tick(30)
    #---------------------------


pygame.quit()