import pygame
import sys
import math
from .heap import Heap
from layout import draw_footer
import random

WIDTH, HEIGHT = 800, 600
clock = pygame.time.Clock()
NODE_RADIUS = 20


def generate_random_event():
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

def heap_visualization(screen, font):
    font = pygame.font.SysFont(None, 24)
    heap = Heap()

    buttons = {
        "Insert Random": pygame.Rect(10, 450, 150, 40),
        "Extract-min": pygame.Rect(170, 450, 150, 40),
        "Reset": pygame.Rect(330, 450, 150, 40),
        "Start Simulation": pygame.Rect(490, 450, 150, 40),
        "Stop Simulation": pygame.Rect(650, 450, 150, 40)
    }

    simulation_running = False
    simulation_interval = 1200
    simulation_timer = 0

    running = True

    while running:
        screen.fill((224, 201, 255))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                running = False

            if event.type == pygame.MOUSEBUTTONDOWN:
                pos = event.pos
                for name, rect in buttons.items():
                    if rect.collidepoint(pos):

                        if name == "Insert Random":
                            key, value = generate_random_event()
                            heap.insert(key, value)

                        elif name == "Extract-min":
                            heap.extract_min()

                        elif name == "Reset":
                            heap.clear()

                        elif name == "Start Simulation":
                            simulation_running = True
                            simulation_timer = pygame.time.get_ticks()

                        elif name == "Stop Simulation":
                            simulation_running = False

        if simulation_running:
            now = pygame.time.get_ticks()
            if now - simulation_timer >= simulation_interval:
                simulation_timer = now
                heap.extract_min()

        draw_heap(screen, font, heap.heap)
        draw_array(screen, font, heap.heap)
        draw_event_info(screen, font, heap)
        draw_buttons(screen, font, buttons)
        draw_ui_text(screen, font)
        draw_footer(screen, "Heap & Priority Queue Visualiser")

        pygame.display.flip()
        clock.tick(30)

def draw_buttons(screen, font, buttons):
    for text, rect in buttons.items():
        pygame.draw.rect(screen, (134, 240, 236), rect)
        pygame.draw.rect(screen, (0, 0, 0), rect, 2)
        label = font.render(text, True, (0, 0, 0))
        screen.blit(label, (rect.x + 10, rect.y + 10))

def draw_ui_text(screen, font):
    label = font.render("ESC: Return to menu", True, (8, 143, 161))
    screen.blit(label, (WIDTH - label.get_width() - 10, 60))

def draw_event_info(screen, font, heap):
    y = HEIGHT - 90

    if heap.peek():
        text = font.render(f"Next event: {heap.peek()}", True, (0, 0, 0))
        screen.blit(text, (10, y))

    if heap.processing_event:
        text = font.render(f"Processing: {heap.processing_event}", True, (200, 0, 0))
        screen.blit(text, (10, y + 55))

def draw_heap(screen, font, heap_list):
    if not heap_list:
        text = font.render("Heap is empty", True, (0, 0, 0))
        screen.blit(text, (WIDTH // 2 - 60, HEIGHT // 2))
        return

    node_positions = []

    for i in range(len(heap_list)):
        level = int(math.log2(i + 1))
        index_in_level = i - (2 ** level - 1)
        gap = WIDTH // (2 ** level + 1)
        x = gap * (index_in_level + 1)
        y = 60 + level * 80
        node_positions.append((x, y))

    # Draw edges
    for i in range(len(heap_list)):
        left = 2 * i + 1
        right = 2 * i + 2
        if left < len(heap_list):
            pygame.draw.line(screen, (0, 0, 0), node_positions[i], node_positions[left], 2)
        if right < len(heap_list):
            pygame.draw.line(screen, (0, 0, 0), node_positions[i], node_positions[right], 2)

    # Draw nodes and labels
    for i, (priority, label) in enumerate(heap_list):
        x, y = node_positions[i]

        pygame.draw.circle(screen, (100, 200, 250), node_positions[i], NODE_RADIUS)
        pygame.draw.circle(screen, (0, 0, 0), node_positions[i], NODE_RADIUS, 2)

        text = font.render(str(priority), True, (0, 0, 0))
        text_rect = text.get_rect(center=node_positions[i])
        screen.blit(text, text_rect)

        lbl_text = font.render(str(label), True, (0, 0, 0))
        lbl_rect = lbl_text.get_rect(center=(x, y + NODE_RADIUS + 15))
        screen.blit(lbl_text, lbl_rect)


def draw_array(screen, font, heap_list):
    if not heap_list:
        return

    start_x = 10
    y = HEIGHT - 70
    margin = 10

    for i, val in enumerate(heap_list):
        text = font.render(str(val), True, (0, 0, 0))
        text_width = text.get_width()

        box_width = text_width + 20
        box_height = 30

        x = start_x + i * (box_width + margin)

        pygame.draw.rect(screen, (250, 171, 225), (x, y, box_width, box_height))
        pygame.draw.rect(screen, (0, 0, 0), (x, y, box_width, box_height), 2)

        text_rect = text.get_rect(center=(x + box_width // 2, y + box_height // 2))
        screen.blit(text, text_rect)
