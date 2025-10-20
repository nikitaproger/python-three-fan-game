import pygame
import sys
import copy

# Инициализация Pygame
pygame.init()

# Константы
WIDTH, HEIGHT = 800, 640
BOARD_SIZE = 8
SQUARE_SIZE = 70
FPS = 60

# Цвета
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BROWN = (139, 69, 19)
CREAM = (245, 222, 179)
GREEN = (0, 255, 0, 128)
RED = (255, 0, 0, 128)
YELLOW = (255, 255, 0, 128)

# Создание окна
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Шахматы с шахом и матом")
clock = pygame.time.Clock()

# Шахматные фигуры
WHITE_PAWN = 'P'
WHITE_ROOK = 'R'
WHITE_KNIGHT = 'N'
WHITE_BISHOP = 'B'
WHITE_QUEEN = 'Q'
WHITE_KING = 'K'

BLACK_PAWN = 'p'
BLACK_ROOK = 'r'
BLACK_KNIGHT = 'n'
BLACK_BISHOP = 'b'
BLACK_QUEEN = 'q'
BLACK_KING = 'k'

def create_board():
    board = [['' for _ in range(BOARD_SIZE)] for _ in range(BOARD_SIZE)]
    
    # Пешки
    for col in range(BOARD_SIZE):
        board[1][col] = BLACK_PAWN
        board[6][col] = WHITE_PAWN
    
    # Черные фигуры
    board[0] = [BLACK_ROOK, BLACK_KNIGHT, BLACK_BISHOP, BLACK_QUEEN, 
                BLACK_KING, BLACK_BISHOP, BLACK_KNIGHT, BLACK_ROOK]
    
    # Белые фигуры
    board[7] = [WHITE_ROOK, WHITE_KNIGHT, WHITE_BISHOP, WHITE_QUEEN,
                WHITE_KING, WHITE_BISHOP, WHITE_KNIGHT, WHITE_ROOK]
    
    return board

def draw_board():
    for row in range(BOARD_SIZE):
        for col in range(BOARD_SIZE):
            color = CREAM if (row + col) % 2 == 0 else BROWN
            pygame.draw.rect(screen, color, (col * SQUARE_SIZE, row * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE))

def draw_pieces(board):
    font = pygame.font.Font(None, SQUARE_SIZE - 10)
    
    for row in range(BOARD_SIZE):
        for col in range(BOARD_SIZE):
            piece = board[row][col]
            if piece:
                text_color = WHITE if piece.isupper() else BLACK
                piece_symbol = get_piece_symbol(piece)

                text = font.render(piece_symbol, True, text_color)
                text_rect = text.get_rect(center=(col * SQUARE_SIZE + SQUARE_SIZE // 2, 
                                                row * SQUARE_SIZE + SQUARE_SIZE // 2))
                screen.blit(text, text_rect)

def get_piece_symbol(piece):
    symbols = {
        'P': 'P', 'p': 'P',  # Pawn
        'R': 'R', 'r': 'R',  # Rook  
        'N': 'N', 'n': 'N',  # kNight
        'B': 'B', 'b': 'B',  # Bishop
        'Q': 'Q', 'q': 'Q',  # Queen
        'K': 'K', 'k': 'K'   # King
    }
    return symbols.get(piece, '')

def get_king_position(board, is_white):
    king = WHITE_KING if is_white else BLACK_KING
    for row in range(BOARD_SIZE):
        for col in range(BOARD_SIZE):
            if board[row][col] == king:
                return (row, col)
    return None

def is_square_under_attack(board, row, col, attacking_is_white):
    temp_board = copy.deepcopy(board)
    
    for r in range(BOARD_SIZE):
        for c in range(BOARD_SIZE):
            piece = temp_board[r][c]
            if piece and piece.isupper() != attacking_is_white:
                moves = get_all_moves_for_piece(temp_board, r, c, piece)
                if (row, col) in moves:
                    return True
    return False

def get_all_moves_for_piece(board, row, col, piece):
    moves = []
    
    if not piece:
        return moves
    
    is_white = piece.isupper()
    
    if piece.upper() == 'P':
        direction = -1 if is_white else 1
        
        if 0 <= row + direction < BOARD_SIZE and board[row + direction][col] == '':
            moves.append((row + direction, col))
            
            start_row = 6 if is_white else 1
            if row == start_row and board[row + 2 * direction][col] == '':
                moves.append((row + 2 * direction, col))
        
        for dcol in [-1, 1]:
            new_row, new_col = row + direction, col + dcol
            if 0 <= new_row < BOARD_SIZE and 0 <= new_col < BOARD_SIZE:
                target = board[new_row][new_col]
                if target and target.isupper() != is_white:
                    moves.append((new_row, new_col))
    
    elif piece.upper() == 'R':
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        for dr, dc in directions:
            for i in range(1, BOARD_SIZE):
                new_row, new_col = row + dr * i, col + dc * i
                if 0 <= new_row < BOARD_SIZE and 0 <= new_col < BOARD_SIZE:
                    target = board[new_row][new_col]
                    if not target:
                        moves.append((new_row, new_col))
                    else:
                        if target.isupper() != is_white:
                            moves.append((new_row, new_col))
                        break
    
    elif piece.upper() == 'N':
        knight_moves = [(-2, -1), (-2, 1), (-1, -2), (-1, 2),
                       (1, -2), (1, 2), (2, -1), (2, 1)]
        for dr, dc in knight_moves:
            new_row, new_col = row + dr, col + dc
            if 0 <= new_row < BOARD_SIZE and 0 <= new_col < BOARD_SIZE:
                target = board[new_row][new_col]
                if not target or target.isupper() != is_white:
                    moves.append((new_row, new_col))
    
    elif piece.upper() == 'B':
        directions = [(1, 1), (1, -1), (-1, 1), (-1, -1)]
        for dr, dc in directions:
            for i in range(1, BOARD_SIZE):
                new_row, new_col = row + dr * i, col + dc * i
                if 0 <= new_row < BOARD_SIZE and 0 <= new_col < BOARD_SIZE:
                    target = board[new_row][new_col]
                    if not target:
                        moves.append((new_row, new_col))
                    else:
                        if target.isupper() != is_white:
                            moves.append((new_row, new_col))
                        break
    
    elif piece.upper() == 'Q':
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0), (1, 1), (1, -1), (-1, 1), (-1, -1)]
        for dr, dc in directions:
            for i in range(1, BOARD_SIZE):
                new_row, new_col = row + dr * i, col + dc * i
                if 0 <= new_row < BOARD_SIZE and 0 <= new_col < BOARD_SIZE:
                    target = board[new_row][new_col]
                    if not target:
                        moves.append((new_row, new_col))
                    else:
                        if target.isupper() != is_white:
                            moves.append((new_row, new_col))
                        break
    
    elif piece.upper() == 'K':
        king_moves = [(-1, -1), (-1, 0), (-1, 1), (0, -1),
                     (0, 1), (1, -1), (1, 0), (1, 1)]
        for dr, dc in king_moves:
            new_row, new_col = row + dr, col + dc
            if 0 <= new_row < BOARD_SIZE and 0 <= new_col < BOARD_SIZE:
                target = board[new_row][new_col]
                if not target or target.isupper() != is_white:
                    moves.append((new_row, new_col))
    
    return moves

def is_in_check(board, is_white):
    king_pos = get_king_position(board, is_white)
    if not king_pos:
        return False
    
    return is_square_under_attack(board, king_pos[0], king_pos[1], is_white)

def get_possible_moves(board, row, col, piece):
    if not piece:
        return []
    
    is_white = piece.isupper()
    all_moves = get_all_moves_for_piece(board, row, col, piece)
    valid_moves = []
    
    for move_row, move_col in all_moves:
        test_board = copy.deepcopy(board)
        test_board[move_row][move_col] = piece
        test_board[row][col] = ''
        
        if not is_in_check(test_board, is_white):
            valid_moves.append((move_row, move_col))
    
    return valid_moves

def is_checkmate(board, is_white):
    if not is_in_check(board, is_white):
        return False
    
    for row in range(BOARD_SIZE):
        for col in range(BOARD_SIZE):
            piece = board[row][col]
            if piece and piece.isupper() == is_white:
                moves = get_possible_moves(board, row, col, piece)
                if moves:
                    return False
    
    return True

def is_stalemate(board, is_white):
    if is_in_check(board, is_white):
        return False
    
    for row in range(BOARD_SIZE):
        for col in range(BOARD_SIZE):
            piece = board[row][col]
            if piece and piece.isupper() == is_white:
                moves = get_possible_moves(board, row, col, piece)
                if moves:
                    return False
    
    return True

def draw_possible_moves(moves):
    for row, col in moves:
        pygame.draw.rect(screen, GREEN, 
                        (col * SQUARE_SIZE, row * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE))

def draw_check_indicator(board, current_player):
    is_white = current_player == 'white'
    king_pos = get_king_position(board, is_white)
    
    if king_pos and is_in_check(board, is_white):
        row, col = king_pos
        pygame.draw.rect(screen, YELLOW, 
                        (col * SQUARE_SIZE, row * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE))

def main():
    board = create_board()
    selected_piece = None
    possible_moves = []
    current_player = 'white'
    game_over = False
    winner = None
    
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            
            elif event.type == pygame.MOUSEBUTTONDOWN and not game_over:
                if event.button == 1:
                    mouse_x, mouse_y = event.pos
                    col = mouse_x // SQUARE_SIZE
                    row = mouse_y // SQUARE_SIZE
                    
                    # Проверяем, что клик внутри доски
                    if 0 <= row < BOARD_SIZE and 0 <= col < BOARD_SIZE:
                        piece = board[row][col]
                        
                        if selected_piece is None:
                            if piece:
                                is_white_piece = piece.isupper()
                                if (current_player == 'white' and is_white_piece) or \
                                   (current_player == 'black' and not is_white_piece):
                                    selected_piece = (row, col)
                                    possible_moves = get_possible_moves(board, row, col, piece)
                        else:
                            if (row, col) in possible_moves:
                                old_row, old_col = selected_piece
                                board[row][col] = board[old_row][old_col]
                                board[old_row][old_col] = ''
                                
                                next_player = 'black' if current_player == 'white' else 'white'
                                if is_checkmate(board, next_player == 'white'):
                                    game_over = True
                                    winner = current_player
                                elif is_stalemate(board, next_player == 'white'):
                                    game_over = True
                                    winner = 'draw'
                                
                                current_player = next_player
                            
                            selected_piece = None
                            possible_moves = []
            
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    board = create_board()
                    selected_piece = None
                    possible_moves = []
                    current_player = 'white'
                    game_over = False
                    winner = None
        
        # Отрисовка
        screen.fill(BLACK)
        draw_board()
        
        # Подсветка шаха
        draw_check_indicator(board, current_player)
        
        if possible_moves:
            draw_possible_moves(possible_moves)
        
        if selected_piece:
            row, col = selected_piece
            pygame.draw.rect(screen, RED, 
                           (col * SQUARE_SIZE, row * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE))
        
        draw_pieces(board)
        
        # Отрисовка информации ПОСЛЕ доски
        font = pygame.font.Font(None, 36)
        
        # Фон для текста
        text_bg = pygame.Rect(BOARD_SIZE * SQUARE_SIZE, 0, WIDTH - BOARD_SIZE * SQUARE_SIZE, HEIGHT)
        pygame.draw.rect(screen, BLACK, text_bg)
        
        # Текущий игрок
        player_text = font.render(f"Ход: {'Белые' if current_player == 'white' else 'Черные'}", True, WHITE)
        screen.blit(player_text, (BOARD_SIZE * SQUARE_SIZE + 20, 20))
        
        # Состояние шаха
        if is_in_check(board, current_player == 'white'):
            check_text = font.render("ШАХ!", True, RED)
            screen.blit(check_text, (BOARD_SIZE * SQUARE_SIZE + 20, 60))
        
        # Подсказки
        controls = [
            "Управление:",
            "ЛКМ - выбор фигуры",
            "R - новая игра"
        ]
        
        for i, text in enumerate(controls):
            control_text = font.render(text, True, WHITE)
            screen.blit(control_text, (BOARD_SIZE * SQUARE_SIZE + 20, 120 + i * 30))
        
        # Конец игры
        if game_over:
            overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 180))
            screen.blit(overlay, (0, 0))
            
            if winner == 'draw':
                result_text = font.render("ПАТ! Ничья", True, WHITE)
            else:
                result_text = font.render(f"МАТ! Победили {'белые' if winner == 'white' else 'черные'}", True, WHITE)
            
            restart_text = font.render("R - новая игра", True, WHITE)
            
            screen.blit(result_text, (WIDTH // 2 - result_text.get_width() // 2, HEIGHT // 2 - 50))
            screen.blit(restart_text, (WIDTH // 2 - restart_text.get_width() // 2, HEIGHT // 2 + 10))
        
        pygame.display.flip()
        clock.tick(FPS)
    
    pygame.quit()
    sys.exit()

def chess():
    main()

if __name__ == "__main__":
    chess()