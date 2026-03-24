import pygame
from constants import SCREEN_WIDTH
from constants import SCREEN_HEIGHT
from logger import log_state
from player import Player

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    pygame.init() # Initialize Pygame
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT)) # get new instance of GUI
    pygame.time.Clock()
    dt = 0

    

    #  groups
    updatable = pygame.sprite.Group() # for sprites that need to be updated each frame
    drawable = pygame.sprite.Group() # for sprites that need to be drawn each frame

    # Add player to the groups
    Player.containers = (updatable, drawable)

    # Player setup
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    while True:
        log_state()
        for even in pygame.event.get():
            if even.type == pygame.QUIT:
                pygame.quit()
                return
        
        # Game drawing and update
        screen.fill("black") # Clear the screen with black color

        for drawable_ in drawable:
            drawable_.draw(screen) # Draw the player
        updatable.update(dt) # Update the player state
        pygame.display.flip() # Update the display
        delta_time = pygame.time.Clock().tick(60) # Limit to 60 FPS
        dt = delta_time / 1000.0 # Convert milliseconds to seconds

        


if __name__ == "__main__":
    main()
