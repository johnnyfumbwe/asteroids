import sys

import pygame
from asteroid import Asteroid
from asteroidfield import AsteroidField
from constants import SCREEN_WIDTH
from constants import SCREEN_HEIGHT
from logger import log_state
from player import Player
from logger import log_event
from shot import Shot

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
    asteroids = pygame.sprite.Group() # for asteroids, which are a specific type of sprite
    shots = pygame.sprite.Group() # for shots, which are a specific type of sprite

    # Add player to the groups
    Player.containers = (updatable, drawable)
    Asteroid.containers = ( asteroids, updatable, drawable)
    Shot.containers = (shots, updatable, drawable)
    AsteroidField.containers = (updatable,)


    # Player setup
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    # Asteroid field setup
    asteroid_field = AsteroidField()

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

        # Check for collisions between player and asteroids
        # end game if there is a collision
        for asteroid in asteroids:
            if player.collides_with(asteroid):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
        
        # Check for collisions between shots and asteroids
        for asteroid in asteroids:
            for shot in shots:
                if shot.collides_with(asteroid):
                    log_event("asteroid_shot")
                    asteroid.split() # Remove the asteroid from all groups
                    shot.kill() # Remove the shot from all groups

        pygame.display.flip() # Update the display
        delta_time = pygame.time.Clock().tick(60) # Limit to 60 FPS
        dt = delta_time / 1000.0 # Convert milliseconds to seconds

        


if __name__ == "__main__":
    main()
