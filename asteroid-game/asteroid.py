import pygame
import random
from logger import log_event


from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH


class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH )

    def update(self, dt: float) -> None:
        self.position += self.velocity * dt

    def split(self) -> None:
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        log_event("asteroid_split")
        self.angle = random.uniform(20, 50)
        self.fVelocity = self.velocity.rotate(self.angle)
        self.sVelocity = self.velocity.rotate(-self.angle)
        self.radius -= ASTEROID_MIN_RADIUS

        self.fAsteroid = Asteroid(self.position.x, self.position.y, self.radius)
        self.fAsteroid.velocity = self.fVelocity
        self.sAsteroid = Asteroid(self.position.x, self.position.y, self.radius)
        self.sAsteroid.velocity = self.sVelocity
        