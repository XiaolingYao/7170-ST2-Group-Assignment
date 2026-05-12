#Task_3_2.py
import pygame
import sys
import random
import math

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
        label_rect = label.get_rect(center=self.rect.center)
        screen.blit(label, label_rect)

    def is_clicked(self, pos):
        return self.rect.collidepoint(pos)

class HeapModule:

    def __init__(self, screen):
        self.screen = screen
        self.width = 600
        self.height = 400
        self.font = pygame.font.SysFont(None, 24)
        self.clock = pygame.time.Clock()
        self.events = []
        self.processing_event = None

        self.heap = heap = []  # min-heap implemented as list

        self.buttons = [
            Button(10, 500, 150, 40, "Insert Random", self.font),
            Button(170, 500, 150, 40, "Extract-min", self.font),
            Button(330, 500, 150, 40, "Reset", self.font),
            Button(490, 500, 150, 40, "Start Simulation", self.font),
            Button(650, 500, 150, 40, "Stop Simulation", self.font)
        ]

        self.simulation_running = False
        self.simulation_timer = 0
        # milliseconds between event pops
        self.simulation_interval = 1200

    def draw_buttons(self):
        for button in self.buttons:
            button.draw(self.screen)

    def draw_ui_text(self):
        label = self.font.render("ESC: Return to menu", True, (8, 143, 161))
        self.screen.blit(label, (self.width - label.get_width() - 10, 60))

    def handle_button_click(self, pos):
        for button in self.buttons:
            if button.is_clicked(pos):
                text = button.text
                button.click_response = True

                if text == "Insert Random":
                    event = self.generate_random_project()
                    self.insert(event)

                elif text == "Extract-min":
                    self.extract_min()

                elif text == "Reset":
                    self.reset()

                elif text == "Start Simulation":
                    self.simulation_running = True
                    self.simulation_timer = pygame.time.get_ticks()

                elif text == "Stop Simulation":
                    self.simulation_running = False


    def draw_heap(self, heap, highlight_indices=[]):
       if not heap:
           text = self.font.render("Heap is empty", True, (0, 0, 0))
           self.screen.blit(text, (self.width // 2 - 60, self.height // 2))
           return

       levels = int(math.log2(len(heap))) + 1
       max_nodes = 2 ** levels - 1
       node_positions = []

       for i in range(len(heap)):
           level = int(math.floor(math.log2(i + 1)))
           index_in_level = i - (2 ** level - 1)
           gap = self.width // (2 ** level + 1)
           x = gap * (index_in_level + 1)
           y = 60 + level * 70
           node_positions.append((x, y))

       # Draw edges
       for i in range(len(heap)):
           left = 2 * i + 1
           right = 2 * i + 2
           if left < len(heap):
               pygame.draw.line(self.screen, (0, 0, 0), node_positions[i], node_positions[left], 2)
           if right < len(heap):
               pygame.draw.line(self.screen, (0, 0, 0), node_positions[i], node_positions[right], 2)

       # Draw nodes
       for i, val in enumerate(heap):
           color = (100, 200, 250)
           if i in highlight_indices:
               color = (255, 100, 100)
           pygame.draw.circle(self.screen, color, node_positions[i], 20)
           text = self.font.render(str(val), True, (0, 0, 0))
           text_rect = text.get_rect(center=node_positions[i])
           self.screen.blit(text, text_rect)

       self.draw_array()

    def draw_array(self):
        # this function draws a grey rectangle for each heap element,
        # adds the value inside, has a black border, and spacing between boxes.
        if not self.heap:
            return

        start_x = 10
        y = self.height - 50 #puts array at bottom of screen

        for i, val in enumerate(self.heap):
            text = self.font.render(str(val), True, (0, 0, 0))
            text_width = text.get_width()

            margin = 15
            box_width = text_width + 20
            box_height = 30

            x = start_x + i * (box_width + margin)

            # draw the box
            pygame.draw.rect(self.screen, (250, 171, 225), (x, y, box_width, box_height))
            pygame.draw.rect(self.screen, (0, 0, 0), (x, y, box_width, box_height), 2)

            # draw the value
            text = self.font.render(str(val), True, (0, 0, 0))
            text_rect = text.get_rect(center=(x + box_width // 2, y + box_height // 2))
            self.screen.blit(text, text_rect)

    def heapify_up(self, index):
       while index > 0:
           parent = (index - 1) // 2
           if self.heap[parent] > self.heap[index]:
               self.heap[parent], self.heap[index] = self.heap[index], self.heap[parent]
               self.draw_heap(self.heap, [parent, index])
               pygame.time.wait(400)
               index = parent
           else:
               break

    def heapify_down(self, index):
       n = len(self.heap)
       while True:
           left = 2 * index + 1
           right = 2 * index + 2
           smallest = index
           if left < n and self.heap[left] < self.heap[smallest]:
               smallest = left
           if right < n and self.heap[right] < self.heap[smallest]:
               smallest = right
           if smallest != index:
               self.heap[index], self.heap[smallest] = self.heap[smallest], self.heap[index]
               self.draw_heap(self.heap, [index, smallest])
               pygame.time.wait(400)
               index = smallest
           else:
               break

    def insert(self, value):
       self.heap.append(value)
       self.draw_heap(self.heap, [len(self.heap) - 1])
       pygame.time.wait(300)
       self.heapify_up(len(self.heap) - 1)

    def generate_random_project(self):
        days = [
            (1, "Monday"),
            (2, "Tuesday"),
            (3, "Wednesday"),
            (4, "Thursday"),
            (5, "Friday"),
            (6, "Saturday"),
            (7, "Sunday")
        ]
        return random.choice(days)

    def draw_event_info(self):
        y = self.height - 90

        # jump to next event
        if self.heap:
            next_event = self.heap[0]
            text = self.font.render(f"Next event: {next_event}", True, (0, 0, 0))
            self.screen.blit(text, (10, y))

        # event currently processing
        if self.processing_event:
            text = self.font.render(f"Processing: {self.processing_event}", True, (200, 0, 0))
            self.screen.blit(text, (10, y + 25))

    def extract_min(self):
       if len(self.heap) == 0:
           return None
       root = self.heap[0]
       self.processing_event = root
       self.heap[0] = self.heap[-1]
       self.heap.pop()

       self.draw_heap(self.heap, [0])
       pygame.time.wait(300)

       if self.heap:
           self.heapify_down(0)
       return root

    def run(self):
       running = True

       while running:
           self.screen.fill((224, 201, 255))

           for event in pygame.event.get():
               if event.type == pygame.QUIT:
                   running = False
               if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                    running = False
               if event.type == pygame.MOUSEBUTTONDOWN:
                    self.handle_button_click(event.pos)

           if self.simulation_running:
               now = pygame.time.get_ticks()
               if now - self.simulation_timer >= self.simulation_interval:
                   self.simulation_timer = now
                   self.extract_min()

           self.draw_heap(self.heap)
           self.draw_event_info()
           self.draw_buttons()
           self.draw_ui_text()

           pygame.display.flip()
           self.clock.tick(30)

       pygame.time.wait(200)

    def reset(self):
        self.heap = []
        self.processing_event = None
        self.simulation_running = False
        self.draw_heap(self.heap)
