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

# ---------------------------

running = True
while running:
    # EVENT HANDLING
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            print(event)
            # w - 119
            # a - 97
            # s - 115
            # d - 100

            if event.key == pygame.K_w:
                circle_y -= 10

            elif event.key == pygame.K_s:
                circle_y += 10

            elif event.key == pygame.K_d:
                circle_x += 10

            elif event.key == pygame.K_a:
                circle_x -= 10

    # GAME STATE UPDATES
    # All game math and comparisons happen here

    keys_pressed = pygame.key.get_pressed()

    if keys_pressed[pygame.K_w]:
        circle_y -= 10

    if keys_pressed[pygame.K_s]:
        circle_y += 10

    if keys_pressed[pygame.K_a]:
        circle_x -= 10

    if keys_pressed[pygame.K_d]:
        circle_x += 10

    # DRAWING
    screen.fill((255, 255, 255))  # always the first drawing command

    pygame.draw.circle(screen, (0, 0, 255), (circle_x, circle_y), 30)

    # Must be the last two lines
    # of the game loop
    pygame.display.flip()
    clock.tick(30)
    #---------------------------


pygame.quit()