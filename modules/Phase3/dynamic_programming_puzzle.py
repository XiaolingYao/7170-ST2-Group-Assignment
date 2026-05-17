import pygame
import sys
from layout import draw_footer

WIDTH, HEIGHT = 800, 600
clock = pygame.time.Clock()

ROWS, COLS = 10, 10
CELL_SIZE = 40
GRID_X, GRID_Y = 60, 100


def count_paths(grid):
    dp = [[0 for _ in range(COLS)] for _ in range(ROWS)]

    if grid[0][0] == 1:
        return dp, 0

    dp[0][0] = 1

    for row in range(ROWS):
        for col in range(COLS):
            if grid[row][col] == 1:
                dp[row][col] = 0
                continue

            if row > 0:
                dp[row][col] += dp[row - 1][col]

            if col > 0:
                dp[row][col] += dp[row][col - 1]

    return dp, dp[ROWS - 1][COLS - 1]


def reconstruct_path(dp, grid):
    path = []
    row = ROWS - 1
    col = COLS - 1

    if dp[row][col] == 0:
        return path

    while row > 0 or col > 0:
        path.append((row, col))

        if row > 0 and dp[row - 1][col] > 0:
            row -= 1
        elif col > 0 and dp[row][col - 1] > 0:
            col -= 1
        else:
            break

    path.append((0, 0))
    path.reverse()
    return path


def has_valid_path_after_change(grid, row, col):
    # Temporarily toggle the clicked cell and check if at least one path remains.
    temp_grid = [r[:] for r in grid]
    temp_grid[row][col] = 0 if temp_grid[row][col] == 1 else 1

    dp, total_paths = count_paths(temp_grid)
    return total_paths > 0


def dynamic_programming_puzzle(screen, font):
    grid = [[0 for _ in range(COLS)] for _ in range(ROWS)]
    total_paths = 0
    highlighted_path = []
    message = "Click cells to add/remove obstacles"

    buttons = {
        "Count Paths": pygame.Rect(520, 120, 180, 40),
        "Reset": pygame.Rect(520, 180, 180, 40),
    }

    running = True

    while running:
        screen.fill((211, 234, 237))

        title = font.render("Dynamic Programming Grid Puzzle", True, (0, 0, 0))
        screen.blit(title, (60, 40))

        subtitle = font.render("Only right and down moves are allowed.", True, (80, 80, 80))
        screen.blit(subtitle, (60, 70))

        instruction = font.render(message, True, (80, 80, 80))
        screen.blit(instruction, (60, 520))

        esc = font.render("ESC: Return to menu", True, (100, 100, 100))
        screen.blit(esc, (540, 40))

        draw_grid(screen, font, grid, highlighted_path)

        for text, rect in buttons.items():
            pygame.draw.rect(screen, (21, 35, 74), rect, border_radius=6)
            pygame.draw.rect(screen, (255, 255, 255), rect, 2, border_radius=6)

            label = font.render(text, True, (255, 255, 255))
            screen.blit(label, label.get_rect(center=rect.center))

        result_text = font.render(f"Total Paths: {total_paths}", True, (0, 0, 0))
        screen.blit(result_text, (520, 260))

        draw_footer(screen, "Puzzle Game - Dynamic Programming Puzzle")
        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False

            elif event.type == pygame.MOUSEBUTTONDOWN:
                pos = event.pos

                for name, rect in buttons.items():
                    if rect.collidepoint(pos):
                        if name == "Count Paths":
                            dp, total_paths = count_paths(grid)
                            highlighted_path = reconstruct_path(dp, grid)

                            if total_paths == 0:
                                message = "No valid path. Remove some obstacles."
                            else:
                                message = "Path counted and reconstructed successfully."

                        elif name == "Reset":
                            grid = [[0 for _ in range(COLS)] for _ in range(ROWS)]
                            total_paths = 0
                            highlighted_path = []
                            message = "Click cells to add/remove obstacles"

                clicked = get_clicked_cell(pos)

                if clicked:
                    row, col = clicked

                    if (row, col) != (0, 0) and (row, col) != (ROWS - 1, COLS - 1):
                        if has_valid_path_after_change(grid, row, col):
                            grid[row][col] = 0 if grid[row][col] == 1 else 1
                            total_paths = 0
                            highlighted_path = []
                            message = "Click cells to add/remove obstacles"
                        else:
                            message = "Obstacle not added: at least one path must remain."

        clock.tick(60)


def get_clicked_cell(pos):
    x, y = pos

    if GRID_X <= x < GRID_X + COLS * CELL_SIZE and GRID_Y <= y < GRID_Y + ROWS * CELL_SIZE:
        col = (x - GRID_X) // CELL_SIZE
        row = (y - GRID_Y) // CELL_SIZE
        return row, col

    return None


def draw_grid(screen, font, grid, path):
    for row in range(ROWS):
        for col in range(COLS):
            rect = pygame.Rect(
                GRID_X + col * CELL_SIZE,
                GRID_Y + row * CELL_SIZE,
                CELL_SIZE,
                CELL_SIZE
            )

            color = (255, 255, 255)

            if grid[row][col] == 1:
                color = (50, 50, 50)

            if (row, col) in path:
                color = (255, 220, 100)

            if (row, col) == (0, 0):
                color = (100, 220, 100)

            if (row, col) == (ROWS - 1, COLS - 1):
                color = (220, 100, 100)

            pygame.draw.rect(screen, color, rect)
            pygame.draw.rect(screen, (0, 0, 0), rect, 1) 