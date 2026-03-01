import pygame
import random
from circleshape import CircleShape
from logger import log_event
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def split(self):
        if self.radius <= ASTEROID_MIN_RADIUS:
            self.kill()
            return
        else:
            log_event("asteroid_split")

            angle = random.uniform(20, 50)
            base_velocity = self.velocity
            v1 = base_velocity.rotate(angle)
            v2 = base_velocity.rotate(-angle)
            v1 *= 1.2
            v2 *= 1.2
            smaller_radius = self.radius - ASTEROID_MIN_RADIUS
            self.kill()

            new_asteroid_1 = Asteroid(self.position[0], self.position[1], smaller_radius)
            new_asteroid_2 = Asteroid(self.position[0], self.position[1], smaller_radius)
            new_asteroid_1.velocity = v1
            new_asteroid_2.velocity = v2
            
            

    def draw(self, Screen):
        pygame.draw.circle(Screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += (self.velocity * dt)