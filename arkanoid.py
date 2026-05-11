import pygame
import random
import sys

# Инициализация Pygame
pygame.init()

# Константы
WIDTH, HEIGHT = 800, 600
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
BLUE = (0, 100, 255)
FPS = 60

# Создание окна
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Арканоид - Простая игра")
clock = pygame.time.Clock()

# Класс ракетки
class Paddle:
    def __init__(self):
        self.width = 100
        self.height = 15
        self.x = WIDTH // 2 - self.width // 2
        self.y = HEIGHT - 40
        self.speed = 8
        self.rect = pygame.Rect(self.x, self.y, self.width, self.height)
    
    def move(self, direction):
        if direction == "left" and self.x > 0:
            self.x -= self.speed
        elif direction == "right" and self.x < WIDTH - self.width:
            self.x += self.speed
        self.rect.x = self.x
    
    def draw(self):
        pygame.draw.rect(screen, BLUE, self.rect)

# Класс мяча
class Ball:
    def __init__(self):
        self.radius = 10
        self.x = WIDTH // 2
        self.y = HEIGHT // 2
        self.speed_x = 5 * random.choice([1, -1])
        self.speed_y = -5
        self.rect = pygame.Rect(self.x, self.y, self.radius * 2, self.radius * 2)
    
    def move(self):
        self.x += self.speed_x
        self.y += self.speed_y
        
        # Отскок от стен
        if self.x <= 0 or self.x >= WIDTH - self.radius * 2:
            self.speed_x *= -1
        if self.y <= 0:
            self.speed_y *= -1
        
        self.rect.x = int(self.x)
        self.rect.y = int(self.y)
    
    def draw(self):
        pygame.draw.circle(screen, RED, (int(self.x), int(self.y)), self.radius)
    
    def reset(self):
        self.x = WIDTH // 2
        self.y = HEIGHT // 2
        self.speed_x = 5 * random.choice([1, -1])
        self.speed_y = -5

# Класс кирпичей
class Brick:
    def __init__(self, x, y):
        self.width = 70
        self.height = 25
        self.rect = pygame.Rect(x, y, self.width, self.height)
        self.active = True
    
    def draw(self):
        if self.active:
            pygame.draw.rect(screen, WHITE, self.rect)
            pygame.draw.rect(screen, BLACK, self.rect, 2)

# Создание кирпичей
def create_bricks():
    bricks = []
    rows = 5
    cols = WIDTH // 80
    for row in range(rows):
        for col in range(cols):
            x = col * 80 + 15
            y = row * 35 + 50
            bricks.append(Brick(x, y))
    return bricks

# Основная функция игры
def main():
    paddle = Paddle()
    ball = Ball()
    bricks = create_bricks()
    score = 0
    font = pygame.font.Font(None, 36)
    
    running = True
    while running:
        clock.tick(FPS)
        
        # Обработка событий
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
        
        # Управление ракеткой
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            paddle.move("left")
        if keys[pygame.K_RIGHT]:
            paddle.move("right")
        
        # Движение мяча
        ball.move()
        
        # Проверка столкновений с ракеткой
        if ball.rect.colliderect(paddle.rect):
            ball.speed_y *= -1
            # Изменяем угол отскока в зависимости от места удара
            hit_pos = (ball.x - paddle.x) / paddle.width
            ball.speed_x = 8 * (hit_pos - 0.5)
        
        # Проверка столкновений с кирпичами
        for brick in bricks:
            if brick.active and ball.rect.colliderect(brick.rect):
                brick.active = False
                ball.speed_y *= -1
                score += 10
                break
        
        # Проверка проигрыша
        if ball.y > HEIGHT:
            ball.reset()
            score = max(0, score - 50)
        
        # Проверка победы
        if all(not brick.active for brick in bricks):
            bricks = create_bricks()
            ball.reset()
        
        # Отрисовка
        screen.fill(BLACK)
        
        paddle.draw()
        ball.draw()
        
        for brick in bricks:
            brick.draw()
        
        # Отображение счета
        score_text = font.render(f"Счет: {score}", True, WHITE)
        screen.blit(score_text, (10, 10))
        
        pygame.display.flip()
    
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
