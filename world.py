import random
from settings import (
    WIDTH, HEIGHT,
    PLATFORM_W, PLATFORM_H,
    PLATFORM_GAP_MIN, PLATFORM_GAP_MAX,
    START_PLATFORMS, MAX_PLATFORMS
)

from entities.platform import Platform
from entities.moving_platform import MovingPlatform


class World:
    """Мир: список платформ, генерация и очистка."""

    def __init__(self):
        self.platforms = []

    def build_start(self):
        self.platforms.clear()

        # нижняя "земля"
        ground = Platform(
            x=WIDTH // 2 - PLATFORM_W // 2,
            y=HEIGHT - 60,
            w=PLATFORM_W + 40,
            h=PLATFORM_H
        )
        self.platforms.append(ground)

        y = HEIGHT - 140
        for _ in range(START_PLATFORMS - 1):
            y -= random.randint(PLATFORM_GAP_MIN, PLATFORM_GAP_MAX)
            self.platforms.append(self._make_platform(random.randint(0, WIDTH - PLATFORM_W), y))

    def _make_platform(self, x: int, y: int):

        if random.random() < 0.22:
            speed = random.choice([-2.0, -1.5, 1.5, 2.0])
            return MovingPlatform(x, y, PLATFORM_W, PLATFORM_H, speed=speed)
        return Platform(x, y, PLATFORM_W, PLATFORM_H)

    def update(self):
        for p in self.platforms:
            p.update()

    def cleanup_and_spawn(self):

        self.platforms = [p for p in self.platforms if p.rect.top < HEIGHT + 80]

        while len(self.platforms) < MAX_PLATFORMS:
            highest_y = min(p.rect.y for p in self.platforms)
            new_y = highest_y - random.randint(PLATFORM_GAP_MIN, PLATFORM_GAP_MAX)
            new_x = random.randint(0, WIDTH - PLATFORM_W)
            self.platforms.append(self._make_platform(new_x, new_y))
