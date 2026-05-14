import pygame
import sys
import heapq
from layout import draw_footer

WIDTH, HEIGHT = 800, 600
clock = pygame.time.Clock()

ROWS, COLS = 15, 15
CELL_SIZE = 30
GRID_X, GRID_Y = 50, 90


def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def find_path(grid, start, end):
    open_set = []
    heapq.heappush(open_set, (0, start))

    came_from = {}
    g_score = {start: 0}
    visited_order = []

    while open_set:
        current = heapq.heappop(open_set)[1]
        visited_order.append(current)

        if current == end:
            path = []
            while current in came_from:
                path.append(current)
                current = came_from[current]
            path.append(start)
            path.reverse()
            return path, visited_order

        row, col = current
        neighbours = [(row - 1, col), (row + 1, col), (row, col - 1), (row, col + 1)]

        for nr, nc in neighbours:
            if 0 <= nr < ROWS and 0 <= nc < COLS and grid[nr][nc] != 1:
                temp_score = g_score[current] + 1
                neighbour = (nr, nc)

                if neighbour not in g_score or temp_score < g_score[neighbour]:
                    came_from[neighbour] = current
                    g_score[neighbour] = temp_score
                    f_score = temp_score + heuristic(neighbour, end)
                    heapq.heappush(open_set, (f_score, neighbour))

    return [], visited_order


def pathfinding_puzzle(screen, font):
    grid = [[0 for _ in range(COLS)] for _ in range(ROWS)]
    start = (0, 0)
    end = (ROWS - 1, COLS - 1)
    mode = "obstacle"
    path = []
    visited = []
    message = "Click cells to place obstacles. Press Run A* to find shortest path."

    buttons = {
        "Obstacle": pygame.Rect(540, 90, 180, 35),
        "Set Start": pygame.Rect(540, 135, 180, 35),
        "Set End": pygame.Rect(540, 180, 180, 35),
        "Run A*": pygame.Rect(540, 225, 180, 35),
        "Reset": pygame.Rect(540, 270, 180, 35),
    }

    running = True

    while running:
        screen.fill((240, 240, 240))

        draw_grid(screen, font, grid, start, end, path, visited)
        draw_buttons(screen, font, buttons, mode)
        draw_instructions(screen, font, message)

        draw_footer(screen, "Puzzle Game - Pathfinding Puzzle")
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
                        if name in ["Obstacle", "Set Start", "Set End"]:
                            mode = name.lower().replace("set ", "")
                            message = f"Mode selected: {name}"
                        elif name == "Run A*":
                            path, visited = find_path(grid, start, end)
                            if path:
                                message = f"Shortest path found. Path length: {len(path)}"
                            else:
                                message = "No path found. Try removing some obstacles."
                        elif name == "Reset":
                            grid = [[0 for _ in range(COLS)] for _ in range(ROWS)]
                            start = (0, 0)
                            end = (ROWS - 1, COLS - 1)
                            path = []
                            visited = []
                            message = "Grid reset."

                clicked_cell = get_clicked_cell(pos)
                if clicked_cell:
                    row, col = clicked_cell
                    path = []
                    visited = []

                    if mode == "obstacle":
                        if (row, col) != start and (row, col) != end:
                            grid[row][col] = 0 if grid[row][col] == 1 else 1
                    elif mode == "start":
                        if grid[row][col] != 1 and (row, col) != end:
                            start = (row, col)
                    elif mode == "end":
                        if grid[row][col] != 1 and (row, col) != start:
                            end = (row, col)

        clock.tick(60)


def get_clicked_cell(pos):
    x, y = pos
    if GRID_X <= x < GRID_X + COLS * CELL_SIZE and GRID_Y <= y < GRID_Y + ROWS * CELL_SIZE:
        col = (x - GRID_X) // CELL_SIZE
        row = (y - GRID_Y) // CELL_SIZE
        return row, col
    return None


def draw_grid(screen, font, grid, start, end, path, visited):
    for row in range(ROWS):
        for col in range(COLS):
            rect = pygame.Rect(GRID_X + col * CELL_SIZE, GRID_Y + row * CELL_SIZE, CELL_SIZE, CELL_SIZE)

            color = (255, 255, 255)

            if (row, col) in visited:
                color = (180, 220, 255)
            if (row, col) in path:
                color = (255, 230, 120)
            if grid[row][col] == 1:
                color = (50, 50, 50)
            if (row, col) == start:
                color = (80, 200, 120)
            if (row, col) == end:
                color = (240, 90, 90)

            pygame.draw.rect(screen, color, rect)
            pygame.draw.rect(screen, (0, 0, 0), rect, 1)


def draw_buttons(screen, font, buttons, mode):
    for name, rect in buttons.items():
        color = (21, 35, 74)
        if name.lower().replace("set ", "") == mode:
            color = (22, 166, 65)

        pygame.draw.rect(screen, color, rect, border_radius=6)
        pygame.draw.rect(screen, (255, 255, 255), rect, 2, border_radius=6)
        text = font.render(name, True, (255, 255, 255))
        screen.blit(text, text.get_rect(center=rect.center))


def draw_instructions(screen, font, message):
    title = font.render("Pathfinding Puzzle - A* Algorithm", True, (0, 0, 0))
    screen.blit(title, (50, 35))

    msg = font.render(message, True, (80, 80, 80))
    screen.blit(msg, (50, 555))

    esc = font.render("ESC: Return to menu", True, (100, 100, 100))
    screen.blit(esc, (560, 35)) 