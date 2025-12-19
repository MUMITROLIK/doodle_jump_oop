import pygame
from settings import (
    WIDTH,
    GRAVITY,
    MOVE_SPEED,
    JUMP_VELOCITY,
    MAX_FALL_SPEED,
    PLAYER_COLOR
)


class Player:
    """Игрок: ввод + физика + приземление на платформы."""

    def __init__(self, x: int, y: int):
        self.rect = pygame.Rect(x, y, 34, 44)
        self.vx = 0.0
        self.vy = 0.0
        self.prev_rect = self.rect.copy()

    def handle_input(self):
        keys = pygame.key.get_pressed()
        self.vx = 0.0

        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.vx = -MOVE_SPEED
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.vx = MOVE_SPEED

    def update(self):
        self.prev_rect = self.rect.copy()

        # гравитация
        self.vy += GRAVITY
        if self.vy > MAX_FALL_SPEED:
            self.vy = MAX_FALL_SPEED

        # движение
        self.rect.x += int(self.vx)
        self.rect.y += int(self.vy)

        # wrap-around по X
        if self.rect.right < 0:
            self.rect.left = WIDTH
        elif self.rect.left > WIDTH:
            self.rect.right = 0

    def try_land_on(self, platforms):
        """
        Приземление только если игрок падает.
        Проверяем, что мы действительно прилетели сверху (а не врезались боком).
        """
        if self.vy <= 0:
            return

        for p in platforms:
            if self.rect.colliderect(p.rect):
                if self.prev_rect.bottom <= p.rect.top + 8:
                    self.rect.bottom = p.rect.top
                    self.vy = -JUMP_VELOCITY
                    break

    def draw(self, screen: pygame.Surface):
        pygame.draw.rect(screen, PLAYER_COLOR, self.rect, border_radius=10)
