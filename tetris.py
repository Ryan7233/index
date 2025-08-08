import pygame
from block import random_block, Block
from board import Board
from ui import UI

DROP_SPEED = {1: 1000, 2: 800, 3: 650, 4: 500, 5: 350}
INACTIVITY_LIMIT = 30000  # 30 seconds

def get_ghost(block: Block, board: Board) -> Block:
    ghost = Block(block.shape, block.x, block.y, block.rotation)
    while ghost.valid(board, dy=1):
        ghost.y += 1
    return ghost


def main():
    pygame.init()
    board = Board()
    current = random_block()
    next_block = random_block()
    ui = UI(board)
    clock = pygame.time.Clock()
    drop_event = pygame.USEREVENT + 1
    pygame.time.set_timer(drop_event, DROP_SPEED[board.level])
    paused = False
    last_input = pygame.time.get_ticks()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                board.update_high_score()
                return
            if event.type in (pygame.WINDOWFOCUSLOST, pygame.ACTIVEEVENT) and getattr(event, 'gain', 0) == 0:
                paused = True
            if event.type == pygame.KEYDOWN:
                last_input = pygame.time.get_ticks()
                if event.key == pygame.K_p:
                    paused = not paused
                if not paused:
                    if event.key == pygame.K_LEFT:
                        current.move(-1, 0, board)
                    elif event.key == pygame.K_RIGHT:
                        current.move(1, 0, board)
                    elif event.key == pygame.K_DOWN:
                        current.move(0, 1, board)
                    elif event.key == pygame.K_UP:
                        current.rotate(board)
            if not paused and event.type == drop_event:
                if not current.move(0, 1, board):
                    board.add_block(current)
                    board.clear_lines()
                    current = next_block
                    next_block = random_block()
                    if not current.valid(board):
                        board.update_high_score()
                        return
                    pygame.time.set_timer(drop_event, DROP_SPEED[board.level])
        if not paused and pygame.time.get_ticks() - last_input > INACTIVITY_LIMIT:
            paused = True

        ghost = get_ghost(current, board) if not paused else None
        if paused:
            ui.draw(current, ghost, next_block)
            ui.draw_pause()
        else:
            ui.draw(current, ghost, next_block)
        clock.tick(60)


if __name__ == "__main__":
    main()
