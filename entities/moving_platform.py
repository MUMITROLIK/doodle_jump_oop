import pygame
from settings import WIDTH, MOVING_PLATFORM_COLOR
from entities.platform import Platform


class MovingPlatform(Platform):
    """Платформа, которая двигается влево-вправо."""

    def __init__(self, x: int, y: int, w: int, h: int, speed: float):
        super().__init__(x, y, w, h)
        self.speed = float(speed)

    def update(self):
        self.rect.x += int(self.speed)

        # отскок от стенок
        if self.rect.left <= 0:
            self.rect.left = 0
            self.speed *= -1
        elif self.rect.right >= WIDTH:
            self.rect.right = WIDTH
            self.speed *= -1

    def draw(self, screen: pygame.Surface):
        pygame.draw.rect(screen, MOVING_PLATFORM_COLOR, self.rect, border_radius=6)
