import pygame
from settings import PLATFORM_COLOR


class Platform:
    """Обычная статичная платформа."""

    def __init__(self, x: int, y: int, w: int, h: int):
        self.rect = pygame.Rect(x, y, w, h)

    def update(self):
        # для статичной платформы ничего не делаем
        return

    def draw(self, screen: pygame.Surface):
        pygame.draw.rect(screen, PLATFORM_COLOR, self.rect, border_radius=6)
