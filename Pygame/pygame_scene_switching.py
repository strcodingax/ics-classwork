# pygame template

import pygame


pygame.init()
pygame.font.init()

WIDTH = 640
HEIGHT = 480
SIZE = (WIDTH, HEIGHT)

screen = pygame.display.set_mode(SIZE)
clock = pygame.time.Clock()

# ---------------------------
# Initialize global variables

title_font = pygame.font.SysFont('Arial', 50)
current_screen = "menu"
# ---------------------------

running = True
while running:
    if current_screen == "menu":
        # 1. Create a keydown event
        # 2. Print out "hello" when you press a key
        # 3. Print out what key is being pressed
        # 4. IF you press I, print out "YOU PRESSED I!"
        # 5. set the current_screen to "instructions"
        # -----
        # 6. In instructions, press ESC to go back to menu

        # EVENT HANDLING
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # GAME STATE UPDATES
        # All game math and comparisons happen here

        # DRAWING
        screen.fill("#7458B5")  # always the first drawing command

        menu_text = title_font.render('Main Menu', True, "#EBF0D5")
        text_rect = menu_text.get_rect()
        x = WIDTH // 2 - text_rect.width // 2
        y = HEIGHT // 2 - text_rect.height // 2
        screen.blit(menu_text, (x, y))
    elif current_screen == "instructions":
        # EVENT HANDLING
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # GAME STATE UPDATES
        # All game math and comparisons happen here

        # DRAWING
        screen.fill("#B58B58")  # always the first drawing command

        menu_text = title_font.render('Instructions', True, "#EBF0D5")
        text_rect = menu_text.get_rect()
        x = WIDTH // 2 - text_rect.width // 2
        y = HEIGHT // 2 - text_rect.height // 2
        screen.blit(menu_text, (x, y))

    # Must be the last two lines
    # of the game loop
    pygame.display.flip()
    clock.tick(30)
    #---------------------------


pygame.quit() 