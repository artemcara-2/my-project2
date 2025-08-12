import pygame
import sys

pygame.init()

# Размеры окна
WIDTH, HEIGHT = 1600, 900
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("PingPong 1p")

# Цвета
RED = (255, 0, 0)
BLACK = (0, 0, 0)
BLUE = (0, 0, 255)
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)

# Параметры мяча
ball_x = 900
ball_y = 450
radius = 50
speed_x = 15
speed_y = 15

# Параметры ракетки
paddlea_x = 0
paddle_y = 0
paddle_width = 50
paddle_height = 250

# Шрифт
font = pygame.font.SysFont(None, 80)
message = ""
message_timer = 0

score = 0
clock = pygame.time.Clock()
running = True

# 💡 Функция точного столкновения круга и прямоугольника
def circle_rect_collision(circle_x, circle_y, radius, rect):
    closest_x = max(rect.left, min(circle_x, rect.right))
    closest_y = max(rect.top, min(circle_y, rect.bottom))
    distance_x = circle_x - closest_x
    distance_y = circle_y - closest_y
    return (distance_x ** 2 + distance_y ** 2) < (radius ** 2)

# 🔁 Основной игровой цикл
while running:
    screen.fill(BLACK)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Управление ракеткой
    keys = pygame.key.get_pressed()
    if keys[pygame.K_UP] or keys[pygame.K_w]:
        paddle_y -= 5
    if keys[pygame.K_DOWN] or keys[pygame.K_s]:
        paddle_y += 5

    # Ограничение движения ракетки
    paddle_y = max(0, min(paddle_y, HEIGHT - paddle_height))

    # Отрисовка объектов
    rect = pygame.draw.rect(screen, RED, (paddlea_x, paddle_y, paddle_width, paddle_height))
    circle = pygame.draw.circle(screen, BLUE, (ball_x, ball_y), radius)

    # Движение мяча
    ball_x += speed_x
    ball_y += speed_y

    # Столкновение с верхом/низом
    if ball_y - radius <= 0 or ball_y + radius >= HEIGHT:
        speed_y = -speed_y

    # Столкновение с ракеткой
    if circle_rect_collision(ball_x, ball_y, radius, rect):
        speed_x = -speed_x
        score += 1
        message = "Молодец!"
        message_timer = pygame.time.get_ticks()

    # ❌ Промах — мяч ударился о левую стену
    if ball_x - radius <= 0:
        message = "Ты лошпет!"
        message_timer = pygame.time.get_ticks()
        score = 0
        ball_x = WIDTH // 2
        ball_y = HEIGHT // 2
        speed_x = 15
        speed_y = 15

    # Отскок от правой стены
    if ball_x + radius >= WIDTH:
        speed_x = -speed_x

    # 🧾 Отображение очков
    score_text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(score_text, (WIDTH // 2 - 150, 30))

    # 💬 Отображение сообщения
    if message:
        if pygame.time.get_ticks() - message_timer < 1000:  # Показывать 1 секунду
            msg_color = GREEN if message == "Молодец!" else RED
            msg_text = font.render(message, True, msg_color)
            screen.blit(msg_text, (WIDTH // 2 - 150, HEIGHT // 2 - 40))
        else:
            message = ""

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()


# 💨 Динамическая скорость мяча и ракетки
base_ball_speed = 15
base_paddle_speed = 5

# Вычисляем текущую скорость в зависимости от очков
current_ball_speed = base_ball_speed + score // 2
current_paddle_speed = base_paddle_speed + score // 5

# Ограничим максимальную скорость
current_ball_speed = min(current_ball_speed, 30)
current_paddle_speed = min(current_paddle_speed, 15)

# Движение мяча
ball_x += speed_x / abs(speed_x) * current_ball_speed
ball_y += speed_y / abs(speed_y) * current_ball_speed

# Управление ракеткой
if keys[pygame.K_UP] or keys[pygame.K_w]:
    paddle_y -= current_paddle_speed
if keys[pygame.K_DOWN] or keys[pygame.K_s]:
    paddle_y += current_paddle_speed
