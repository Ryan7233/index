from typing import List
import os

SCORES = {1: 100, 2: 300, 3: 500, 4: 800}
HIGH_SCORE_FILE = "highscore.txt"

class Board:
    width: int = 10
    height: int = 20

    def __init__(self):
        self.grid: List[List[tuple]] = [[0] * self.width for _ in range(self.height)]
        self.score = 0
        self.lines_cleared = 0
        self.level = 1
        self.high_score = 0
        if os.path.exists(HIGH_SCORE_FILE):
            try:
                with open(HIGH_SCORE_FILE, "r", encoding="utf-8") as f:
                    self.high_score = int(f.read().strip() or 0)
            except ValueError:
                self.high_score = 0

    def add_block(self, block):
        for y, row in enumerate(block.image()):
            for x, cell in enumerate(row):
                if cell:
                    self.grid[block.y + y][block.x + x] = block.color

    def clear_lines(self):
        new_grid = [row for row in self.grid if 0 in row]
        cleared = self.height - len(new_grid)
        for _ in range(cleared):
            new_grid.insert(0, [0] * self.width)
        self.grid = new_grid
        if cleared:
            self.lines_cleared += cleared
            self.score += SCORES.get(cleared, 0)
            self.level = min(5, self.lines_cleared // 10 + 1)
            self.update_high_score()
        return cleared

    def update_high_score(self):
        if self.score > self.high_score:
            self.high_score = self.score
            with open(HIGH_SCORE_FILE, "w", encoding="utf-8") as f:
                f.write(str(self.high_score))

    def game_over(self):
        return any(self.grid[0])
