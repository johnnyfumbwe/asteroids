import pygame
from circleshape import CircleShape
from constants import SHOT_RADIUS


class Shot(CircleShape):
    def __init__(self, x, y, angle):
        super().__init__(x, y, SHOT_RADIUS) 
        self.angle = angle
    
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius)
    
    def update(self, dt):
        # Move the shot in the direction of the angle
        direction = pygame.Vector2(1, 0).rotate(self.angle)
        self.position += direction * 400 * dt # 400 is the speed of the shot