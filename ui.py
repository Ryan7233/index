import pygame

CELL_SIZE = 30
WINDOW_WIDTH = 400
WINDOW_HEIGHT = 600

class UI:
    def __init__(self, board):
        self.board = board
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("Tetris for Kids")
        self.font = pygame.font.SysFont("Arial", 24)

    def draw_cell(self, x, y, color):
        rect = pygame.Rect(x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE)
        pygame.draw.rect(self.screen, color, rect)
        pygame.draw.rect(self.screen, (0, 0, 0), rect, 1)

    def _draw_text(self, text, x, y):
        surface = self.font.render(text, True, (0, 0, 0))
        self.screen.blit(surface, (x, y))

    def draw(self, current, ghost, next_block):
        self.screen.fill((255, 255, 255))
        # draw grid and existing blocks
        for y in range(self.board.height):
            for x in range(self.board.width):
                cell = self.board.grid[y][x]
                if cell:
                    self.draw_cell(x, y, cell)
                else:
                    pygame.draw.rect(
                        self.screen,
                        (200, 200, 200),
                        pygame.Rect(x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE),
                        1,
                    )
        # ghost
        if ghost:
            for y, row in enumerate(ghost.image()):
                for x, cell in enumerate(row):
                    if cell:
                        self.draw_cell(ghost.x + x, ghost.y + y, (200, 200, 200))
        # current block
        for y, row in enumerate(current.image()):
            for x, cell in enumerate(row):
                if cell:
                    self.draw_cell(current.x + x, current.y + y, current.color)
        # next block
        start_x = self.board.width * CELL_SIZE + 20
        start_y = 60
        self._draw_text("Next:", start_x, 20)
        for y, row in enumerate(next_block.image()):
            for x, cell in enumerate(row):
                if cell:
                    rect = pygame.Rect(
                        start_x + x * CELL_SIZE,
                        start_y + y * CELL_SIZE,
                        CELL_SIZE,
                        CELL_SIZE,
                    )
                    pygame.draw.rect(self.screen, next_block.color, rect)
                    pygame.draw.rect(self.screen, (0, 0, 0), rect, 1)
        # score and level
        self._draw_text(f"Score: {self.board.score}", start_x, 200)
        self._draw_text(f"Level: {self.board.level}", start_x, 230)
        self._draw_text(f"High: {self.board.high_score}", start_x, 260)
        pygame.display.flip()

    def draw_pause(self):
        overlay = self.font.render("Paused", True, (0, 0, 0))
        rect = overlay.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2))
        self.screen.blit(overlay, rect)
        pygame.display.flip()
