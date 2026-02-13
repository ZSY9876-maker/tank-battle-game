import pygame
import random
import sys
from enum import Enum

# 初始化pygame
pygame.init()

# 游戏常量
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
GRID_SIZE = 20
FPS = 60

# 颜色定义
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
GRAY = (128, 128, 128)
DARK_GRAY = (64, 64, 64)

# 方向枚举
class Direction(Enum):
    UP = (0, -1)
    DOWN = (0, 1)
    LEFT = (-1, 0)
    RIGHT = (1, 0)

class GameObject:
    def __init__(self, x, y, width, height, color):
        self.rect = pygame.Rect(x, y, width, height)
        self.color = color

    def draw(self, screen):
        pygame.draw.rect(screen, self.color, self.rect)

class Bullet(GameObject):
    def __init__(self, x, y, direction, owner='player'):
        super().__init__(x, y, 8, 8, YELLOW if owner == 'player' else RED)
        self.direction = direction
        self.speed = 7
        self.owner = owner
        self.active = True

    def update(self):
        dx, dy = self.direction.value
        self.rect.x += dx * self.speed
        self.rect.y += dy * self.speed

        # 检查是否超出屏幕
        if (self.rect.x < 0 or self.rect.x > SCREEN_WIDTH or
            self.rect.y < 0 or self.rect.y > SCREEN_HEIGHT):
            self.active = False

class Tank(GameObject):
    def __init__(self, x, y, color, is_player=True):
        super().__init__(x, y, 40, 40, color)
        self.is_player = is_player
        self.direction = Direction.UP
        self.speed = 3
        self.bullets = []
        self.last_shot = 0
        self.shot_cooldown = 500  # 毫秒
        self.lives = 3 if is_player else 1

    def move(self, dx, dy, obstacles, other_tanks):
        new_rect = self.rect.copy()
        new_rect.x += dx
        new_rect.y += dy

        # 边界检查
        if new_rect.x < 0 or new_rect.right > SCREEN_WIDTH:
            return
        if new_rect.y < 0 or new_rect.bottom > SCREEN_HEIGHT:
            return

        # 障碍物碰撞检测
        for obstacle in obstacles:
            if new_rect.colliderect(obstacle.rect):
                return

        # 其他坦克碰撞检测
        for tank in other_tanks:
            if tank != self and new_rect.colliderect(tank.rect):
                return

        self.rect = new_rect

    def shoot(self):
        current_time = pygame.time.get_ticks()
        if current_time - self.last_shot >= self.shot_cooldown:
            self.last_shot = current_time
            # 子弹从坦克中心发射
            bullet_x = self.rect.centerx - 4
            bullet_y = self.rect.centery - 4
            owner = 'player' if self.is_player else 'enemy'
            bullet = Bullet(bullet_x, bullet_y, self.direction, owner)
            self.bullets.append(bullet)
            return bullet
        return None

    def update_bullets(self):
        self.bullets = [b for b in self.bullets if b.active]
        for bullet in self.bullets:
            bullet.update()

    def draw(self, screen):
        # 绘制坦克主体
        pygame.draw.rect(screen, self.color, self.rect)

        # 绘制炮管
        gun_rect = pygame.Rect(0, 0, 8, 20)
        gun_rect.center = self.rect.center
        if self.direction == Direction.UP:
            gun_rect.midbottom = self.rect.midtop
        elif self.direction == Direction.DOWN:
            gun_rect.midtop = self.rect.midbottom
        elif self.direction == Direction.LEFT:
            gun_rect.midright = self.rect.midleft
            gun_rect = pygame.Rect(gun_rect.x, gun_rect.y, 20, 8)
        elif self.direction == Direction.RIGHT:
            gun_rect.midleft = self.rect.midright
            gun_rect = pygame.Rect(gun_rect.x, gun_rect.y, 20, 8)

        pygame.draw.rect(screen, DARK_GRAY, gun_rect)

        # 绘制子弹
        for bullet in self.bullets:
            bullet.draw(screen)

class PlayerTank(Tank):
    def __init__(self):
        super().__init__(SCREEN_WIDTH // 2 - 20, SCREEN_HEIGHT - 60, BLUE, True)

    def handle_input(self, keys, obstacles, enemy_tanks):
        dx, dy = 0, 0
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            dx = -self.speed
            self.direction = Direction.LEFT
        elif keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            dx = self.speed
            self.direction = Direction.RIGHT
        elif keys[pygame.K_UP] or keys[pygame.K_w]:
            dy = -self.speed
            self.direction = Direction.UP
        elif keys[pygame.K_DOWN] or keys[pygame.K_s]:
            dy = self.speed
            self.direction = Direction.DOWN

        if dx != 0 or dy != 0:
            self.move(dx, dy, obstacles, enemy_tanks)

class EnemyTank(Tank):
    def __init__(self):
        x = random.choice([50, SCREEN_WIDTH - 100, SCREEN_WIDTH // 2 - 20])
        y = random.choice([50, 150, 250])
        super().__init__(x, y, RED, False)
        self.speed = 2
        self.direction_change_timer = 0
        self.shoot_timer = random.randint(0, 1000)

    def update(self, obstacles, player_tank, other_enemies):
        # 随机改变方向
        self.direction_change_timer += 1
        if self.direction_change_timer > 60:
            self.direction_change_timer = 0
            self.direction = random.choice(list(Direction))

        # 移动
        dx, dy = self.direction.value
        dx *= self.speed
        dy *= self.speed
        self.move(dx, dy, obstacles, [player_tank] + other_enemies)

        # 随机射击
        self.shoot_timer += 1
        if self.shoot_timer > 90:
            self.shoot_timer = 0
            self.shoot()

        self.update_bullets()

class Wall(GameObject):
    def __init__(self, x, y, destructible=False):
        color = GRAY if destructible else DARK_GRAY
        super().__init__(x, y, GRID_SIZE, GRID_SIZE, color)
        self.destructible = destructible

class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("坦克大战 - Tank Battle")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 36)
        self.reset_game()

    def reset_game(self):
        self.player = PlayerTank()
        self.enemies = [EnemyTank() for _ in range(3)]
        self.walls = self.create_walls()
        self.game_over = False
        self.victory = False
        self.score = 0

    def create_walls(self):
        walls = []
        # 创建一些随机墙
        for _ in range(30):
            x = random.randint(0, SCREEN_WIDTH // GRID_SIZE - 1) * GRID_SIZE
            y = random.randint(0, SCREEN_HEIGHT // GRID_SIZE - 1) * GRID_SIZE
            # 避免在玩家和敌人生成位置生成墙
            if (y < SCREEN_HEIGHT - 150 and
                not (200 < x < 600 and y < 300)):
                walls.append(Wall(x, y, destructible=True))

        # 创建一些不可破坏的墙
        for _ in range(10):
            x = random.randint(0, SCREEN_WIDTH // GRID_SIZE - 1) * GRID_SIZE
            y = random.randint(0, SCREEN_HEIGHT // GRID_SIZE - 1) * GRID_SIZE
            if (y < SCREEN_HEIGHT - 150 and
                not (200 < x < 600 and y < 300)):
                walls.append(Wall(x, y, destructible=False))

        return walls

    def check_collisions(self):
        # 玩家子弹与敌人碰撞
        for bullet in self.player.bullets[:]:
            for enemy in self.enemies[:]:
                if bullet.rect.colliderect(enemy.rect):
                    self.player.bullets.remove(bullet)
                    self.enemies.remove(enemy)
                    self.score += 100
                    # 生成新敌人
                    self.enemies.append(EnemyTank())
                    break

        # 敌人子弹与玩家碰撞
        for enemy in self.enemies:
            for bullet in enemy.bullets[:]:
                if bullet.rect.colliderect(self.player.rect):
                    enemy.bullets.remove(bullet)
                    self.player.lives -= 1
                    if self.player.lives <= 0:
                        self.game_over = True
                    break

        # 子弹与墙碰撞
        for tank in [self.player] + self.enemies:
            for bullet in tank.bullets[:]:
                for wall in self.walls[:]:
                    if bullet.rect.colliderect(wall.rect):
                        if wall.destructible:
                            self.walls.remove(wall)
                        tank.bullets.remove(bullet)
                        break

    def update(self):
        if self.game_over or self.victory:
            return

        keys = pygame.key.get_pressed()
        self.player.handle_input(keys, self.walls, self.enemies)

        if keys[pygame.K_SPACE]:
            self.player.shoot()

        self.player.update_bullets()

        for enemy in self.enemies:
            other_enemies = [e for e in self.enemies if e != enemy]
            enemy.update(self.walls, self.player, other_enemies)

        self.check_collisions()

    def draw(self):
        self.screen.fill(BLACK)

        # 绘制墙
        for wall in self.walls:
            wall.draw(self.screen)

        # 绘制敌人
        for enemy in self.enemies:
            enemy.draw(self.screen)

        # 绘制玩家
        self.player.draw(self.screen)

        # 绘制UI
        score_text = self.font.render(f"分数: {self.score}", True, WHITE)
        lives_text = self.font.render(f"生命: {self.player.lives}", True, WHITE)
        self.screen.blit(score_text, (10, 10))
        self.screen.blit(lives_text, (10, 50))

        if self.game_over:
            game_over_text = self.font.render("游戏结束! 按R重新开始", True, RED)
            text_rect = game_over_text.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2))
            self.screen.blit(game_over_text, text_rect)

        pygame.display.flip()

    def run(self):
        running = True
        while running:
            self.clock.tick(FPS)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_r and (self.game_over or self.victory):
                        self.reset_game()
                    elif event.key == pygame.K_ESCAPE:
                        running = False

            self.update()
            self.draw()

        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    game = Game()
    game.run()
