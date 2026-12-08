# pygame template

import pygame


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

circle_dx = 0

# ---------------------------

running = True
while running:
    # EVENT HANDLING
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        # elif event.type == pygame.KEYDOWN:
            # instead of printing out '{key} was pressed'
            # move the circle by changing the appropriate
            # position variable 'circle_x' or 'circle_y'

            # if event.key == pygame.K_w:
            #     circle_y -= 10
            # elif event.key == pygame.K_a:
            #     circle_x -= 10
            # elif event.key == pygame.K_s:
            #     circle_y += 10
            # elif event.key == pygame.K_d:
            #     circle_x += 10

    # GAME STATE UPDATES
    # All game math and comparisons happen here

    keys_pressed = pygame.key.get_pressed()
    if keys_pressed[pygame.K_w]:
        circle_y -= 10

    if keys_pressed[pygame.K_s]:
        circle_y += 10

    if keys_pressed[pygame.K_a]:
        circle_dx -= 1

    if keys_pressed[pygame.K_d]:
        circle_dx += 1

    circle_dx *= 0.85
    circle_x += circle_dx

    # DRAWING
    screen.fill((255, 255, 255))  # always the first drawing command

    pygame.draw.circle(screen, (0, 0, 255), (circle_x, circle_y), 30)

    # Must be the last two lines
    # of the game loop
    pygame.display.flip()
    clock.tick(30)
    #---------------------------


pygame.quit()