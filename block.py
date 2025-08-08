import random
from dataclasses import dataclass

COLORS = {
    'I': (0, 128, 255),  # blue
    'J': (255, 165, 0),  # orange for L/J? mapping for children: J maybe different but keep orange for simplicity
    'L': (255, 165, 0),
    'O': (255, 255, 0),
    'S': (0, 255, 0),
    'T': (160, 32, 240),
    'Z': (255, 0, 0),
}

SHAPES = {
    'I': [
        [[1, 1, 1, 1]],
        [[1], [1], [1], [1]],
    ],
    'J': [
        [[0, 1], [0, 1], [1, 1]],
        [[1, 1, 1], [0, 0, 1]],
        [[1, 1], [1, 0], [1, 0]],
        [[1, 0, 0], [1, 1, 1]],
    ],
    'L': [
        [[1, 0], [1, 0], [1, 1]],
        [[0, 0, 1], [1, 1, 1]],
        [[1, 1], [0, 1], [0, 1]],
        [[1, 1, 1], [1, 0, 0]],
    ],
    'O': [
        [[1, 1], [1, 1]],
    ],
    'S': [
        [[0, 1, 1], [1, 1, 0]],
        [[1, 0], [1, 1], [0, 1]],
    ],
    'T': [
        [[0, 1, 0], [1, 1, 1]],
        [[1, 0], [1, 1], [1, 0]],
        [[1, 1, 1], [0, 1, 0]],
        [[0, 1], [1, 1], [0, 1]],
    ],
    'Z': [
        [[1, 1, 0], [0, 1, 1]],
        [[0, 1], [1, 1], [1, 0]],
    ],
}

@dataclass
class Block:
    shape: str
    x: int = 3
    y: int = 0
    rotation: int = 0

    @property
    def color(self):
        return COLORS[self.shape]

    def image(self):
        return SHAPES[self.shape][self.rotation]

    def rotate(self, board):
        old_rotation = self.rotation
        self.rotation = (self.rotation + 1) % len(SHAPES[self.shape])
        if not self.valid(board):
            self.rotation = old_rotation

    def valid(self, board, dx=0, dy=0):
        grid = board.grid
        for y, row in enumerate(self.image()):
            for x, cell in enumerate(row):
                if cell:
                    new_x = self.x + x + dx
                    new_y = self.y + y + dy
                    if new_x < 0 or new_x >= board.width or new_y >= board.height:
                        return False
                    if new_y >= 0 and grid[new_y][new_x]:
                        return False
        return True

    def move(self, dx, dy, board):
        if self.valid(board, dx, dy):
            self.x += dx
            self.y += dy
            return True
        return False


def random_block():
    return Block(random.choice(list(SHAPES.keys())))
