import pygame
import random
import sys

def aimmap():
# Инициализация Pygame
    pygame.init()

    # Настройки экрана
    WIDTH, HEIGHT = 800, 600
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Простой шутер")

    # Цвета
    WHITE = (255, 255, 255)
    RED = (255, 0, 0)
    BLACK = (0, 0, 0)
    GREEN = (0, 255, 0)

    # Игрок
    player_size = 30
    player_x = WIDTH // 2 - player_size // 2
    player_y = HEIGHT - player_size - 20

    # Мишени
    targets = []
    target_radius = 25
    target_speed = 2
    spawn_timer = 0

    # Счет
    score = 0
    font = pygame.font.Font(None, 36)

    # Основной игровой цикл
    clock = pygame.time.Clock()
    running = True

    while running:
        # Обработка событий
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                # Выстрел при клике мыши
                mouse_x, mouse_y = pygame.mouse.get_pos()

                # Проверка попадания по мишеням
                for target in targets[:]:
                    distance = ((mouse_x - target[0]) ** 2 + (mouse_y - target[1]) ** 2) ** 0.5
                    if distance <= target_radius:
                        targets.remove(target)
                        score += 1

        # Спавн новых мишеней
        spawn_timer += 1
        if spawn_timer >= 30:  # Каждую секунду (60 кадров)
            targets.append([
                random.randint(target_radius, WIDTH - target_radius),
                random.randint(50, HEIGHT // 2),
                random.choice([-1, 1]) * target_speed,  # Направление по X
                target_speed  # Скорость по Y
            ])
            spawn_timer = 0

        # Движение мишеней
        for target in targets[:]:
            target[0] += target[2]  # Движение по X
            target[1] += target[3]  # Движение по Y

            # Отскок от краев
            if target[0] <= target_radius or target[0] >= WIDTH - target_radius:
                target[2] *= -1
            if target[1] <= target_radius or target[1] >= HEIGHT - target_radius:
                target[3] *= -1

        # Отрисовка
        screen.fill(BLACK)

        # Отрисовка прицела (крестик)
        mouse_x, mouse_y = pygame.mouse.get_pos()
        pygame.draw.line(screen, GREEN, (mouse_x - 15, mouse_y), (mouse_x + 15, mouse_y), 2)
        pygame.draw.line(screen, GREEN, (mouse_x, mouse_y - 15), (mouse_x, mouse_y + 15), 2)

        # Отрисовка мишеней
        for target in targets:
            pygame.draw.circle(screen, RED, (int(target[0]), int(target[1])), target_radius)
            pygame.draw.circle(screen, WHITE, (int(target[0]), int(target[1])), target_radius - 5)

        # Отрисовка счета
        score_text = font.render(f"Счет: {score}", True, WHITE)
        screen.blit(score_text, (10, 10))

        # Обновление экрана
        pygame.display.flip()
        clock.tick(60)

    pygame.quit()
    sys.exit()


