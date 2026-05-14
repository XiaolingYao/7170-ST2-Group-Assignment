import pygame
import sys

from .graph import Graph
from layout import draw_footer

WIDTH, HEIGHT = 800, 600
clock = pygame.time.Clock()
NODE_RADIUS = 25


def graph_visualization(screen, font):
    # Generate the initial Graph
    graph = Graph(directed=False, weighted=False)
    for vertex in ['A', 'B', 'C', 'D', 'E', 'F']:
        graph.add_vertex(vertex)
    edges = [
        ('A', 'B'),
        ('A', 'C'),
        ('B', 'D'),
        ('B', 'E'),
        ('C', 'F'),
        ('E', 'F')
    ]
    for v1, v2 in edges:
        graph.add_edge(v1, v2)

    nodes_pos = {
        'A': (100, 200),
        'B': (250, 160),
        'C': (250, 300),
        'D': (400, 150),
        'E': (500, 250),
        'F': (400, 400)
    }

    running = True
    selected_start = 'A'
    current_action = None

    traversal_nodes = []
    highlight_idx = 0
    highlight_done = True

    visited = set()
    current = None

    buttons = draw_buttons(screen, font)

    while running:
        draw_graph(screen, font, graph, nodes_pos, visited, current, selected_start)
        buttons = draw_buttons(screen, font)
        draw_ui_text(screen, font, selected_start)
        draw_footer(screen, "Visualiser for Graph")
        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False

            elif event.type == pygame.MOUSEBUTTONDOWN and highlight_done:
                pos = event.pos

                clicked_node = get_clicked_node(pos, nodes_pos)
                if clicked_node is not None:
                    selected_start = clicked_node
                    visited = set()
                    current = None

                for name, rect in buttons.items():
                    if rect.collidepoint(pos):
                        current_action = name

        if current_action:
            if current_action == "Run BFS":
                traversal_nodes = graph.bfs(selected_start)
                highlight_idx = 0
                highlight_done = False

            elif current_action == "Run DFS":
                traversal_nodes = graph.dfs(selected_start)
                highlight_idx = 0
                highlight_done = False

            elif current_action == "Reset":
                visited = set()
                current = None
                traversal_nodes = []
                highlight_done = True
                selected_start = 'A'

            current_action = None

        if not highlight_done and highlight_idx < len(traversal_nodes):

            current = traversal_nodes[highlight_idx]
            visited = set(traversal_nodes[:highlight_idx])

            draw_graph(screen, font, graph, nodes_pos, visited, current, selected_start)
            draw_buttons(screen, font)
            draw_ui_text(screen, font, selected_start)
            draw_footer(screen, "Visualiser for Graph: BFS and DFS traversal")

            pygame.display.flip()
            pygame.time.wait(500)

            highlight_idx += 1

            if highlight_idx >= len(traversal_nodes):
                visited = set(traversal_nodes)
                current = None
                highlight_done = True

        clock.tick(60)


def get_clicked_node(pos, nodes_pos):
    mouse_x, mouse_y = pos
    for node, (x, y) in nodes_pos.items():
        distance = ((mouse_x - x) ** 2 + (mouse_y - y) ** 2) ** 0.5
        if distance <= NODE_RADIUS:
            return node
    return None


def draw_graph(screen, font, graph, nodes_pos, visited=None, current=None, selected_start=None):
    if visited is None:
        visited = set()

    screen.fill((115, 18, 133))
    for node, neighbors in graph.graph.items():
        x1, y1 = nodes_pos[node]
        for neighbor in neighbors:
            x2, y2 = nodes_pos[neighbor]
            pygame.draw.line(screen, (0, 0, 0), (x1, y1), (x2, y2), 2)
    for node, (x, y) in nodes_pos.items():
        draw_node(screen, font, x, y, node, visited, current, selected_start)


def draw_node(screen, font, x, y, value, visited=None, current=None, selected_start=None):
    if visited is None:
        visited = set()

    color = (200, 200, 200)
    if value == selected_start:
        color = (120, 180, 255)
    if value in visited:
        color = (100, 200, 100)
    if value == current:
        color = (255, 100, 100)

    pygame.draw.circle(screen, color, (x, y), NODE_RADIUS)
    pygame.draw.circle(screen, (0, 0, 0), (x, y), NODE_RADIUS, 2)

    text = font.render(str(value), True, (0, 0, 0))
    text_rect = text.get_rect(center=(x, y))
    screen.blit(text, text_rect)


def draw_buttons(screen, font):
    buttons = {
        "Run BFS": pygame.Rect(10, 500, 120, 40),
        "Run DFS": pygame.Rect(140, 500, 120, 40),
        "Reset": pygame.Rect(270, 500, 120, 40),
    }
    for text, rect in buttons.items():
        pygame.draw.rect(screen, (134, 240, 236), rect)
        pygame.draw.rect(screen, (0, 0, 0), rect, 2)
        button_text = font.render(text, True, (0, 0, 0))
        screen.blit(button_text, (rect.x + 10, rect.y + 10))
    return buttons


def draw_ui_text(screen, font, selected_start):
    label = font.render("ESC: Return to menu", True, (25, 209, 203))
    screen.blit(label, (550, 20))

    start_text = font.render(f"Start node: {selected_start}", True, (255, 255, 255))
    screen.blit(start_text, (10, 20))

    hint_text = font.render("Click a node to choose start node", True, (255, 255, 255))
    screen.blit(hint_text, (10, 50))