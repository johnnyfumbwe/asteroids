import random
import pygame
from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, ASTEROID_MIN_RADIUS, LINE_WIDTH
from logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        
    def draw(self, screen):
        pygame.draw.circle(screen, "white", (self.position.x, self.position.y), self.radius, LINE_WIDTH)
    
    def update(self, dt):
        self.position += self.velocity * dt
    

    def split(self):
        self.kill() # Remove the asteroid from all groups
        
        # Only split if the asteroid is large enough
        if self.radius <= ASTEROID_MIN_RADIUS: 
            return
        
        # Create two smaller asteroids with random velocities
        log_event("asteroid_split")
        random_angle = random.uniform(20, 50) # Random x velocity
        velocity_1 = self.velocity.rotate(random_angle) # Random rotation
        velocity_2 = self.velocity.rotate(-random_angle) # Random rotation in the opposite direction

        new_radius = self.radius - ASTEROID_MIN_RADIUS # New radius for the smaller asteroids
        asteroid_1 = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid_1.velocity = velocity_1 * 1.2
        asteroid_2 = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid_2.velocity = velocity_2 * 1.2