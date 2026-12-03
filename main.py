"""Крестики-нолики: игрок ходит мышью, компьютер отвечает ноликом."""

import random

import pygame


WIDTH, HEIGHT = 600, 740
BOARD_X, BOARD_Y, CELL_SIZE = 60, 170, 160
RESTART_RECT = pygame.Rect(160, 670, 280, 48)
RANDOM_MOVE_CHANCE = 0.6  # Лёгкий уровень: 60% ходов выбираются случайно.
WIN_LINES = (
    (0, 1, 2), (3, 4, 5), (6, 7, 8),  # Строки.
    (0, 3, 6), (1, 4, 7), (2, 5, 8),  # Столбцы.
    (0, 4, 8), (2, 4, 6),              # Диагонали.
)
BACKGROUND = (19, 24, 39)
TILE = (35, 44, 65)
HOVER = (48, 59, 83)
TEXT = (239, 242, 255)
MUTED = (167, 178, 204)
PURPLE = (173, 151, 255)
YELLOW = (255, 202, 111)
GREEN = (137, 226, 181)


class TicTacToe:
    """Хранит поле, очередь хода и результат текущей партии."""

    def __init__(self):
        self.reset()

    def reset(self):
        self.board = [""] * 9
        self.turn = "X"
        self.result = None
        self.winning_line = None

    def find_winning_line(self, mark):
        for line in WIN_LINES:
            if all(self.board[index] == mark for index in line):
                return line
        return None

    def play(self, index):
        """Делает допустимый ход и проверяет победу или ничью."""
        if self.result is not None or not 0 <= index < 9 or self.board[index]:
            return False

        self.board[index] = self.turn
        self.winning_line = self.find_winning_line(self.turn)
        if self.winning_line:
            self.result = self.turn
        elif all(self.board):
            self.result = "draw"
        else:
            self.turn = "O" if self.turn == "X" else "X"
        return True

    def choose_computer_move(self):
        """Иногда ходить случайно, иначе искать победу или блокировать игрока."""
        if self.result is not None or self.turn != "O":
            return None
        empty = [index for index, mark in enumerate(self.board) if not mark]
        if not empty:
            return None

        # Компьютер может не заметить угрозу: у игрока есть шанс собрать ряд.
        if random.random() < RANDOM_MOVE_CHANCE:
            return random.choice(empty)

        # Примеряем ход и сразу возвращаем клетку в исходное состояние.
        for mark in ("O", "X"):
            for index in empty:
                self.board[index] = mark
                winning_line = self.find_winning_line(mark)
                self.board[index] = ""
                if winning_line:
                    return index

        if 4 in empty:
            return 4
        corners = [index for index in (0, 2, 6, 8) if index in empty]
        return random.choice(corners or empty)


def cell_rect(index):
    """Прямоугольник клетки с небольшим промежутком между соседями."""
    row, column = divmod(index, 3)
    return pygame.Rect(
        BOARD_X + column * CELL_SIZE + 5,
        BOARD_Y + row * CELL_SIZE + 5,
        CELL_SIZE - 10,
        CELL_SIZE - 10,
    )


def draw_text(screen, font, text, y, color=TEXT):
    image = font.render(text, True, color)
    screen.blit(image, image.get_rect(center=(WIDTH // 2, y)))


def draw_game(screen, game, fonts):
    title_font, normal_font, small_font = fonts
    screen.fill(BACKGROUND)
    draw_text(screen, title_font, "Крестики-нолики", 43)
    draw_text(screen, small_font, "Лёгкий уровень  •  Вы — X  •  Компьютер — O", 81, MUTED)
    draw_text(screen, small_font, "Соберите три знака в ряд", 104, MUTED)

    if game.result == "X":
        status, color = "Вы победили!", GREEN
    elif game.result == "O":
        status, color = "Компьютер победил", YELLOW
    elif game.result == "draw":
        status, color = "Ничья! Попробуем ещё?", TEXT
    elif game.turn == "O":
        status, color = "Компьютер думает…", YELLOW
    else:
        status, color = "Ваш ход — нажмите на клетку", PURPLE
    draw_text(screen, normal_font, status, 132, color)

    mouse = pygame.mouse.get_pos()
    for index, mark in enumerate(game.board):
        rect = cell_rect(index)
        color = TILE
        if game.winning_line and index in game.winning_line:
            color = (38, 76, 67)
        elif not mark and game.result is None and game.turn == "X":
            if rect.collidepoint(mouse):
                color = HOVER
        pygame.draw.rect(screen, color, rect, border_radius=18)

        cx, cy = rect.center
        if mark == "X":
            pygame.draw.line(screen, PURPLE, (cx - 35, cy - 35), (cx + 35, cy + 35), 8)
            pygame.draw.line(screen, PURPLE, (cx + 35, cy - 35), (cx - 35, cy + 35), 8)
        elif mark == "O":
            pygame.draw.circle(screen, YELLOW, (cx, cy), 39, 8)

    button_color = (192, 174, 255) if RESTART_RECT.collidepoint(mouse) else PURPLE
    pygame.draw.rect(screen, button_color, RESTART_RECT, border_radius=14)
    draw_text(screen, normal_font, "Новая игра", RESTART_RECT.centery, BACKGROUND)


def main():
    pygame.init()
    try:
        screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Крестики-нолики — лёгкий уровень")
        fonts = (
            pygame.font.SysFont("arial", 36, bold=True),
            pygame.font.SysFont("arial", 24),
            pygame.font.SysFont("arial", 18),
        )
        clock = pygame.time.Clock()
        game = TicTacToe()
        computer_at = None
        running = True

        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False
                    elif event.key == pygame.K_r:
                        game.reset()
                        computer_at = None
                elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    if RESTART_RECT.collidepoint(event.pos):
                        game.reset()
                        computer_at = None
                    elif game.turn == "X" and game.result is None:
                        for index in range(9):
                            if cell_rect(index).collidepoint(event.pos) and game.play(index):
                                if game.result is None:
                                    computer_at = pygame.time.get_ticks() + 400
                                break

            if not running:
                break

            # Задержка измеряется в миллисекундах, окно остаётся отзывчивым.
            if computer_at is not None and pygame.time.get_ticks() >= computer_at:
                index = game.choose_computer_move()
                if index is not None:
                    game.play(index)
                computer_at = None

            draw_game(screen, game, fonts)
            pygame.display.flip()
            clock.tick(60)
    finally:
        pygame.quit()


if __name__ == "__main__":
    main()
