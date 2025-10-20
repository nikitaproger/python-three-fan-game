import pygame
import random
import time

# Инициализация Pygame
pygame.init()

# Цвета
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
CYAN = (0, 255, 255)
BLUE = (0, 0, 255)
ORANGE = (255, 165, 0)
YELLOW = (255, 255, 0)
GREEN = (0, 255, 0)
PURPLE = (128, 0, 128)
RED = (255, 0, 0)

# Настройки игры
BLOCK_SIZE = 30
GRID_WIDTH = 10
GRID_HEIGHT = 20
SCREEN_WIDTH = BLOCK_SIZE * (GRID_WIDTH + 6)
SCREEN_HEIGHT = BLOCK_SIZE * GRID_HEIGHT

# Фигуры тетриса (тетрамино)
SHAPES = [
    [[1, 1, 1, 1]],  # I
    [[1, 1], [1, 1]],  # O
    [[1, 1, 1], [0, 1, 0]],  # T
    [[1, 1, 1], [1, 0, 0]],  # J
    [[1, 1, 1], [0, 0, 1]],  # L
    [[0, 1, 1], [1, 1, 0]],  # S
    [[1, 1, 0], [0, 1, 1]]   # Z
]

COLORS = [CYAN, YELLOW, PURPLE, BLUE, ORANGE, GREEN, RED]

class Tetris:
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Тетрис")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 36)
        self.reset_game()

    def reset_game(self):
        self.grid = [[0 for _ in range(GRID_WIDTH)] for _ in range(GRID_HEIGHT)]
        self.current_piece = self.new_piece()
        self.game_over = False
        self.score = 0
        self.level = 1
        self.fall_speed = 0.5  # секунды на одну клетку
        self.last_fall_time = time.time()  # Время последнего падения

    def new_piece(self):
        # Выбираем случайную фигуру
        shape = random.choice(SHAPES)
        color = COLORS[SHAPES.index(shape)]
        return {
            'shape': shape,
            'color': color,
            'x': GRID_WIDTH // 2 - len(shape[0]) // 2,
            'y': 0
        }

    def valid_move(self, piece, x_offset=0, y_offset=0):
        for y, row in enumerate(piece['shape']):
            for x, cell in enumerate(row):
                if cell:
                    new_x = piece['x'] + x + x_offset
                    new_y = piece['y'] + y + y_offset
                    
                    if (new_x < 0 or new_x >= GRID_WIDTH or 
                        new_y >= GRID_HEIGHT or 
                        (new_y >= 0 and self.grid[new_y][new_x])):
                        return False
        return True

    def rotate_piece(self):
        # Поворачиваем фигуру
        shape = self.current_piece['shape']
        rotated = list(zip(*reversed(shape)))
        rotated = [list(row) for row in rotated]
        
        old_shape = self.current_piece['shape']
        self.current_piece['shape'] = rotated
        
        # Если поворот невозможен - возвращаем старую форму
        if not self.valid_move(self.current_piece):
            self.current_piece['shape'] = old_shape

    def lock_piece(self):
        # Фиксируем фигуру на поле
        for y, row in enumerate(self.current_piece['shape']):
            for x, cell in enumerate(row):
                if cell:
                    if self.current_piece['y'] + y < 0:
                        self.game_over = True
                        return
                    self.grid[self.current_piece['y'] + y][self.current_piece['x'] + x] = self.current_piece['color']
        
        # Проверяем заполненные линии
        self.clear_lines()
        
        # Создаем новую фигуру
        self.current_piece = self.new_piece()
        
        # Если новая фигура не может разместиться - игра окончена
        if not self.valid_move(self.current_piece):
            self.game_over = True

    def clear_lines(self):
        lines_cleared = 0
        for y in range(GRID_HEIGHT - 1, -1, -1):
            if all(self.grid[y]):
                lines_cleared += 1
                # Удаляем линию
                for y2 in range(y, 0, -1):
                    self.grid[y2] = self.grid[y2 - 1][:]
                self.grid[0] = [0 for _ in range(GRID_WIDTH)]
        
        # Обновляем счет
        if lines_cleared == 1:
            self.score += 100
        elif lines_cleared == 2:
            self.score += 300
        elif lines_cleared == 3:
            self.score += 500
        elif lines_cleared == 4:
            self.score += 800
        
        # Увеличиваем скорость с ростом счета
        self.level = self.score // 1000 + 1
        self.fall_speed = max(0.05, 0.5 - (self.level - 1) * 0.05)  # Минимальная скорость 0.05 сек

    def draw_grid(self):
        # Рисуем сетку
        for y in range(GRID_HEIGHT):
            for x in range(GRID_WIDTH):
                pygame.draw.rect(self.screen, WHITE, 
                               [x * BLOCK_SIZE, y * BLOCK_SIZE, BLOCK_SIZE, BLOCK_SIZE], 1)
                if self.grid[y][x]:
                    pygame.draw.rect(self.screen, self.grid[y][x],
                                   [x * BLOCK_SIZE + 1, y * BLOCK_SIZE + 1, BLOCK_SIZE - 2, BLOCK_SIZE - 2])

    def draw_piece(self):
        # Рисуем текущую фигуру
        for y, row in enumerate(self.current_piece['shape']):
            for x, cell in enumerate(row):
                if cell:
                    pygame.draw.rect(self.screen, self.current_piece['color'],
                                   [(self.current_piece['x'] + x) * BLOCK_SIZE + 1,
                                    (self.current_piece['y'] + y) * BLOCK_SIZE + 1,
                                    BLOCK_SIZE - 2, BLOCK_SIZE - 2])

    def draw_info(self):
        # Рисуем информацию
        score_text = self.font.render(f"Счет: {self.score}", True, WHITE)
        level_text = self.font.render(f"Уровень: {self.level}", True, WHITE)
        speed_text = self.font.render(f"Скорость: {1/self.fall_speed:.1f}x", True, WHITE)
        
        self.screen.blit(score_text, [GRID_WIDTH * BLOCK_SIZE + 10, 20])
        self.screen.blit(level_text, [GRID_WIDTH * BLOCK_SIZE + 10, 60])
        self.screen.blit(speed_text, [GRID_WIDTH * BLOCK_SIZE + 10, 100])
        
        # Подсказки управления
        controls = [
            "Управление:",
            "← → - двигать",
            "↑ - повернуть",
            "↓ - ускорить",
            "Пробел - сбросить",
            "R - перезапуск"
        ]
        
        for i, text in enumerate(controls):
            control_text = self.font.render(text, True, WHITE)
            self.screen.blit(control_text, [GRID_WIDTH * BLOCK_SIZE + 10, 160 + i * 30])
        
        if self.game_over:
            game_over_text = self.font.render("ИГРА ОКОНЧЕНА!", True, RED)
            restart_text = self.font.render("R - перезапуск", True, WHITE)
            self.screen.blit(game_over_text, [GRID_WIDTH * BLOCK_SIZE + 10, 340])
            self.screen.blit(restart_text, [GRID_WIDTH * BLOCK_SIZE + 10, 380])

    def run(self):
        while True:
            current_time = time.time()
            delta_time = current_time - self.last_fall_time
            
            # Обработка событий
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return
                
                if event.type == pygame.KEYDOWN:
                    if not self.game_over:
                        if event.key == pygame.K_LEFT:
                            if self.valid_move(self.current_piece, x_offset=-1):
                                self.current_piece['x'] -= 1
                        elif event.key == pygame.K_RIGHT:
                            if self.valid_move(self.current_piece, x_offset=1):
                                self.current_piece['x'] += 1
                        elif event.key == pygame.K_DOWN:
                            if self.valid_move(self.current_piece, y_offset=1):
                                self.current_piece['y'] += 1
                                self.last_fall_time = current_time  # Сбрасываем таймер при ручном движении вниз
                        elif event.key == pygame.K_UP:
                            self.rotate_piece()
                        elif event.key == pygame.K_SPACE:
                            # Мгновенное падение
                            while self.valid_move(self.current_piece, y_offset=1):
                                self.current_piece['y'] += 1
                            self.lock_piece()
                            self.last_fall_time = current_time
                    
                    if event.key == pygame.K_r:
                        self.reset_game()

            # Автоматическое падение (ИСПРАВЛЕННАЯ ЧАСТЬ)
            if not self.game_over and delta_time >= self.fall_speed:
                if self.valid_move(self.current_piece, y_offset=1):
                    self.current_piece['y'] += 1
                else:
                    self.lock_piece()
                self.last_fall_time = current_time

            # Отрисовка
            self.screen.fill(BLACK)
            self.draw_grid()
            self.draw_piece()
            self.draw_info()
            
            pygame.display.flip()
            self.clock.tick(60)  # 60 FPS

def tetris():

        game = Tetris()
        game.run()
        pygame.quit()
