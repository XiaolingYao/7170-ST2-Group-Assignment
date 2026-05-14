import pygame
import sys
import heapq
import random
from layout import draw_footer

WIDTH, HEIGHT = 800, 600
clock = pygame.time.Clock()


def event_queue_simulator(screen, font):
    heap = []
    processed = None

    event_names = [
        "Email", "Meeting", "Task",
        "Phone Call", "Reminder", "Security Alert"
    ]

    buttons = {
        "Add Event": pygame.Rect(40, 60, 160, 40),
        "Process Event": pygame.Rect(220, 60, 160, 40),
        "Reset": pygame.Rect(400, 60, 160, 40),
    }

    running = True

    while running:
        screen.fill((240, 240, 240))

        title = font.render("Event Queue Simulator (Heap Priority Queue)", True, (0, 0, 0))
        screen.blit(title, (40, 20))

        info = font.render("ESC: Return to menu", True, (100, 100, 100))
        screen.blit(info, (600, 20))

        for text, rect in buttons.items():
            pygame.draw.rect(screen, (21, 35, 74), rect, border_radius=6)
            pygame.draw.rect(screen, (255, 255, 255), rect, 2, border_radius=6)

            label = font.render(text, True, (255, 255, 255))
            screen.blit(label, label.get_rect(center=rect.center))

        queue_title = font.render("Event Queue:", True, (0, 0, 0))
        screen.blit(queue_title, (40, 130))

        for i, event in enumerate(sorted(heap)):
            priority, name = event

            box = pygame.Rect(40, 170 + i * 50, 300, 40)

            pygame.draw.rect(screen, (150, 210, 250), box)
            pygame.draw.rect(screen, (0, 0, 0), box, 1)

            text = font.render(f"Priority {priority} - {name}", True, (0, 0, 0))
            screen.blit(text, (50, 180 + i * 50))

        if processed:
            processed_text = font.render(
                f"Processing Event: Priority {processed[0]} - {processed[1]}",
                True,
                (180, 0, 0)
            )
            screen.blit(processed_text, (40, 520))

        draw_footer(screen, "Puzzle Game - Event Queue Simulator")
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

                        if name == "Add Event":
                            priority = random.randint(1, 10)
                            event_name = random.choice(event_names)

                            heapq.heappush(heap, (priority, event_name))

                        elif name == "Process Event":
                            if heap:
                                processed = heapq.heappop(heap)

                        elif name == "Reset":
                            heap = []
                            processed = None

        clock.tick(60) 