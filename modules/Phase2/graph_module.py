
#== task_3_1.py==
import pygame
import sys
import collections

class Button:
    def __init__(self, x, y, w, h, text, font):
        self.rect = pygame.Rect(x, y, w, h)
        self.text = text
        self.font = font
        self.click_response = False

    def draw(self, screen):
        if self.click_response:
            # color when clicked
            color = (202, 255, 253)
        else:
            # resting color
            color = (134, 240, 236)

        pygame.draw.rect(screen, color, self.rect)
        pygame.draw.rect(screen, (0, 0, 0), self.rect, 2)

        label = self.font.render(self.text, True, (0, 0, 0))
        screen.blit(label, (self.rect.x + 10, self.rect.y + 10))

    def is_clicked(self, pos):
        return self.rect.collidepoint(pos)

class GraphModule:

    def __init__(self, screen):
        self.screen = screen
        self.width = 600
        self.height = 400
        self.font = pygame.font.SysFont(None, 24)
        self.selected_algorithm = None
        self.start = 'A'

        self.buttons = [
            Button(10, 500, 120, 40, "Run BFS", self.font),
            Button(140, 500, 120, 40, "Run DFS", self.font),
            Button(270, 500, 120, 40, "Reset", self.font),
            Button(400, 500, 120, 40, "Back", self.font)
        ]

    # Graph nodes positioned manually
    nodes_pos = {
       'A': (100, 100),
       'B': (250, 60),
       'C': (250, 200),
       'D': (400, 100),
       'E': (500, 150),
       'F': (400, 300)
    }

    graph = {
       'A': ['B', 'C'],
       'B': ['A', 'D', 'E'],
       'C': ['A', 'F'],
       'D': ['B'],
       'E': ['B', 'F'],
       'F': ['C', 'E']
    }



    def draw_buttons(self):
        for button in self.buttons:
            button.draw(self.screen)

    def draw_ui_text(self):
        label = self.font.render("ESC: Return to menu", True, (25, 209, 203))
        self.screen.blit(label, (self.width - label.get_width() - 1, 60))

    def draw_graph(self, visited=None, frontier=None, current=None):
        if visited is None: visited = set()
        if frontier is None: frontier = set()
        self.screen.fill((115, 18, 133))


        # Draw edges
        for node, neighbors in self.graph.items():
            x1, y1 = self.nodes_pos[node]
            for n in neighbors:
                x2, y2 = self.nodes_pos[n]
                pygame.draw.line(self.screen, (0, 0, 0), (x1, y1), (x2, y2), 2)

        # Draw nodes
        for node, (x, y) in self.nodes_pos.items():

            color = (200, 200, 200)
            if node in visited:
                color = (100, 200, 100)
            if node in frontier:
                color = (255, 200, 100)
            if node == current:
                color = (255, 100, 100)

            pygame.draw.circle(self.screen, color, (x, y), 25)
            text = self.font.render(node, True, (0, 0, 0))
            text_rect = text.get_rect(center=(x, y))
            self.screen.blit(text, text_rect)

    def handle_button_click(self, pos):
        for button in self.buttons:
            if button.is_clicked(pos):
                button.click_response = True
                text = button.text

                if text in ["Run BFS", "Run DFS"]:
                    self.selected_algorithm = text

                elif text == "Back":
                    self.running = False

                elif text == "Reset":
                    self.reset()

    def bfs_generator(self):
       visited = set()
       queue = collections.deque([self.start])

       while queue:
           current = queue.popleft()
           visited.add(current)

           self.draw_graph(visited=visited, frontier=set(queue), current=current)
           pygame.display.flip()
           yield

           for neighbor in self.graph[current]:
               if neighbor not in visited and neighbor not in queue:
                   queue.append(neighbor)


    def dfs_generator(self):
        visited = set()
        stack = [self.start]

        while stack:
            current = stack.pop()
            if current not in visited:
                visited.add(current)

                self.draw_graph(visited=visited, frontier=set(stack), current=current)
                pygame.display.flip()
                yield

                for neighbor in reversed(self.graph[current]):
                    if neighbor not in visited:
                        stack.append(neighbor)

    def run(self):
        self.running = True

        self.draw_graph()
        self.draw_buttons()
        self.draw_ui_text()
        pygame.display.flip()

        while self.running:


            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return
                if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                    running = False
                if event.type == pygame.MOUSEBUTTONDOWN:
                    self.handle_button_click(event.pos)


            # --- STEP 3: Advance BFS/DFS one step per frame ---
            if hasattr(self, "algo_gen") and self.algo_gen is not None:
                try:
                    next(self.algo_gen)
                except StopIteration:
                    self.algo_gen = None

            if self.selected_algorithm == "Run BFS":
                self.algo_gen = self.bfs_generator()
                self.selected_algorithm = None



            elif self.selected_algorithm == "Run DFS":
                self.algo_gen = self.dfs_generator()
                self.selected_algorithm = None

            self.draw_buttons()
            self.draw_ui_text()
            pygame.display.flip()

            pygame.time.wait(30)

    def reset(self):
        self.selected_algorithm = None
        self.draw_graph()
        self.draw_buttons()
        self.draw_ui_text()
        pygame.display.flip()

