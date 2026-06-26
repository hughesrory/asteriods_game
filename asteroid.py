import pygame
from circleshape import CircleShape
from logger import log_event
from constants import LINE_WIDTH
from constants import ASTEROID_MIN_RADIUS
import random

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self,screen):
        pygame.draw.circle(screen,"white", self.position, self.radius, LINE_WIDTH)

    def update(self,dt):
        self.position += (self.velocity * dt)


    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            angle = random.uniform(20,50)

            rotated_aster_1  = self.velocity.rotate(angle)
            rotated_aster_2  = self.velocity.rotate(-angle)

            old_radius = self.radius
            new_radius = old_radius - ASTEROID_MIN_RADIUS

            asteroid_split_1 = Asteroid(self.position.x, self.position.y, new_radius)
            asteroid_split_2 = Asteroid(self.position.x, self.position.y, new_radius)
            
            asteroid_split_1.velocity = rotated_aster_1 * 1.2
            asteroid_split_2.velocity = rotated_aster_2 * 1.2
