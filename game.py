import pygame

from settings import WIDTH, HEIGHT, FPS, BG_COLOR, TEXT_COLOR
from entities.player import Player
from camera import Camera
from world import World


class Game:
    """Главный класс: цикл игры, события, обновление и отрисовка."""

    def __init__(self):
        pygame.init()
        pygame.display.set_caption("Doodle Jump (simple, OOP)")
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont("arial", 22)

        self.running = True
        self.best = 0

        self.camera = Camera()
        self.world = World()

        self.reset()

    def reset(self):
        self.score = 0
        self.game_over = False

        self.player = Player(WIDTH // 2 - 17, HEIGHT - 140)
        self.world.build_start()

    def handle_events(self):
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                self.running = False

            if e.type == pygame.KEYDOWN:
                if e.key == pygame.K_ESCAPE:
                    self.running = False

                if self.game_over and e.key == pygame.K_r:
                    self.reset()

    def update(self):
        if self.game_over:
            return

        self.player.handle_input()
        self.player.update()

        self.world.update()
        self.player.try_land_on(self.world.platforms)

        # применяем камеру и добавляем очки
        gained = self.camera.apply(self.player, self.world.platforms)
        self.score += gained

        self.world.cleanup_and_spawn()

        # проигрыш, если упал ниже экрана
        if self.player.rect.top > HEIGHT + 60:
            self.game_over = True
            self.best = max(self.best, self.score)

    def draw_ui(self):
        score_txt = self.font.render(f"Score: {self.score}", True, TEXT_COLOR)
        best_txt = self.font.render(f"Best: {max(self.best, self.score)}", True, TEXT_COLOR)
        self.screen.blit(score_txt, (12, 10))
        self.screen.blit(best_txt, (12, 34))

        if self.game_over:
            msg1 = self.font.render("GAME OVER", True, (200, 60, 60))
            msg2 = self.font.render("Press R to restart", True, TEXT_COLOR)
            self.screen.blit(msg1, (WIDTH // 2 - msg1.get_width() // 2, HEIGHT // 2 - 30))
            self.screen.blit(msg2, (WIDTH // 2 - msg2.get_width() // 2, HEIGHT // 2 + 2))

    def draw(self):
        self.screen.fill(BG_COLOR)

        for p in self.world.platforms:
            p.draw(self.screen)

        self.player.draw(self.screen)
        self.draw_ui()

        pygame.display.flip()

    def run(self):
        while self.running:
            self.clock.tick(FPS)
            self.handle_events()
            self.update()
            self.draw()

        pygame.quit()
