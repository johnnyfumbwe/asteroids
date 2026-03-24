import pygame
from constants import SCREEN_WIDTH
from constants import SCREEN_HEIGHT
from logger import log_state

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    pygame.init() # Initialize Pygame
    screen = pygame.display.set_mode() # get new instance of GUI

    while True:
        log_state()
        for even in pygame.event.get():
            if even.type == pygame.QUIT:
                pygame.quit()
                return

        screen.fill("black") # Clear the screen with black color
        pygame.display.flip() # Update the display


if __name__ == "__main__":
    main()
