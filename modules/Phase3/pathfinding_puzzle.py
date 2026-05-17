import pygame
import sys
from layout import draw_footer
from modules.Phase2.graph import Graph

WIDTH, HEIGHT = 800, 600
clock = pygame.time.Clock()

ROWS, COLS = 15, 15
CELL_SIZE = 30
GRID_X, GRID_Y = 50, 120


def build_grid_graph(grid):
    graph = Graph(directed=False, weighted=True)

    for row in range(ROWS):
        for col in range(COLS):
            if grid[row][col] != 1:
                graph.add_vertex((row, col))

    for row in range(ROWS):
        for col in range(COLS):
            if grid[row][col] != 1:
                neighbours = [
                    (row - 1, col),
                    (row + 1, col),
                    (row, col - 1),
                    (row, col + 1)
                ]

                for nr, nc in neighbours:
                    if 0 <= nr < ROWS and 0 <= nc < COLS and grid[nr][nc] != 1:
                        graph.add_edge((row, col), (nr, nc), 1)

    return graph


def find_path(grid, start, end):
    graph = build_grid_graph(grid)
    result = graph.shortest_path_weight(start, end)

    if result is None:
        return [], []

    distance, path = result

    # Only highlight the final shortest path.
    # This avoids showing unrelated BFS traversal nodes.
    visited_order = path

    return path, visited_order


def pathfinding_puzzle(screen, font):
    grid = [[0 for _ in range(COLS)] for _ in range(ROWS)]
    start = (0, 0)
    end = (ROWS - 1, COLS - 1)
    mode = "obstacle"
    path = []
    visited = []
    message = "Click cells to place obstacles. Press Find Shortest Path."

    buttons = {
        "Obstacle": pygame.Rect(540, 120, 200, 35),
        "Set Start": pygame.Rect(540, 165, 200, 35),
        "Set End": pygame.Rect(540, 210, 200, 35),
        "Find Shortest Path": pygame.Rect(540, 255, 200, 35),
        "Reset": pygame.Rect(540, 300, 200, 35),
    }

    running = True

    while running:
        screen.fill((211, 234, 237))

        draw_grid(screen, grid, start, end, path, visited)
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

                        elif name == "Find Shortest Path":
                            path, visited = find_path(grid, start, end)

                            if path:
                                # Path length means number of moves/edges, not number of cells.
                                message = f"Shortest path found. Path length: {len(path) - 1}"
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


def draw_grid(screen, grid, start, end, path, visited):
    for row in range(ROWS):
        for col in range(COLS):
            rect = pygame.Rect(
                GRID_X + col * CELL_SIZE,
                GRID_Y + row * CELL_SIZE,
                CELL_SIZE,
                CELL_SIZE
            )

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
    title = font.render("Pathfinding Puzzle - Graph Shortest Path", True, (0, 0, 0))
    screen.blit(title, (50, 20))

    graph_note = font.render("Grid cells are graph nodes | Edge weight = 1", True, (80, 80, 80))
    screen.blit(graph_note, (50, 55))

    reuse_note = font.render("Reuses Graph class from Phase 2", True, (80, 80, 80))
    screen.blit(reuse_note, (50, 80))

    msg = font.render(message, True, (80, 80, 80))
    screen.blit(msg, (50, 580))

    esc = font.render("ESC: Return to menu", True, (100, 100, 100))
    screen.blit(esc, (560, 35)) 