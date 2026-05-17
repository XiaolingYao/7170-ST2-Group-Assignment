import pygame
import sys
import random

from layout import draw_footer
from modules.Phase2.heap import Heap

WIDTH, HEIGHT = 800, 600
clock = pygame.time.Clock()


def add_event(event_heap, event_name, priority, scheduled_time):
    # Reuses the Heap class from Phase 2.
    # Key uses priority first and time second.
    # Lower priority number is processed first.
    time_number = int(scheduled_time.replace(":", ""))
    event_heap.insert((priority, time_number), (scheduled_time, event_name))


def process_event(event_heap):
    return event_heap.extract_min()


def event_queue_simulator(screen, font):
    event_heap = Heap()
    processed_event = None
    event_counter = 0

    small_font = pygame.font.SysFont(None, 23)
    title_font = pygame.font.SysFont(None, 28)

    event_names = ["Email", "Meeting", "Task", "Phone Call", "Reminder", "Security Alert"]

    buttons = {
        "Add Event": pygame.Rect(40, 70, 160, 40),
        "Process Event": pygame.Rect(215, 70, 180, 40),
        "Reset": pygame.Rect(410, 70, 130, 40),
    }

    running = True

    while running:
        screen.fill((211, 234, 237))

        title = title_font.render("Event Queue Simulator - Phase 2 Heap", True, (0, 0, 0))
        screen.blit(title, (40, 25))

        esc_text = small_font.render("ESC: Return to menu", True, (100, 100, 100))
        screen.blit(esc_text, (610, 28))

        for label, rect in buttons.items():
            pygame.draw.rect(screen, (21, 35, 74), rect, border_radius=6)
            pygame.draw.rect(screen, (255, 255, 255), rect, 2, border_radius=6)

            text = small_font.render(label, True, (255, 255, 255))
            screen.blit(text, text.get_rect(center=rect.center))

        queue_title = small_font.render("Scheduled Events using Phase 2 Heap:", True, (0, 0, 0))
        screen.blit(queue_title, (40, 135))

        if len(event_heap.heap) == 0:
            empty_text = small_font.render("No events in queue.", True, (120, 120, 120))
            screen.blit(empty_text, (40, 175))
        else:
            for i, item in enumerate(sorted(event_heap.heap)[:7]):
                key, value = item
                priority, time_number = key
                scheduled_time, event_name = value

                box = pygame.Rect(40, 175 + i * 42, 435, 32)
                pygame.draw.rect(screen, (180, 220, 255), box)
                pygame.draw.rect(screen, (0, 0, 0), box, 1)

                event_text = small_font.render(
                    f"Priority {priority} | Time {scheduled_time} | {event_name}",
                    True,
                    (0, 0, 0)
                )
                screen.blit(event_text, (50, 183 + i * 42))

        explanation_title = small_font.render("How it works:", True, (0, 0, 0))
        screen.blit(explanation_title, (500, 135))

        explanation = [
            "Uses Phase 2 Heap class.",
            "Events have priority and time.",
            "Lower priority is processed first.",
            "Same priority: earlier time first.",
            "Process Event removes heap root."
        ]

        for i, line in enumerate(explanation):
            line_text = small_font.render(line, True, (60, 60, 60))
            screen.blit(line_text, (500, 170 + i * 28))

        if processed_event is not None:
            key, value = processed_event
            priority, time_number = key
            scheduled_time, event_name = value

            processed_text = small_font.render(
                f"Last processed: Priority {priority} | Time {scheduled_time} | {event_name}",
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
                mouse_pos = event.pos

                for label, rect in buttons.items():
                    if rect.collidepoint(mouse_pos):

                        if label == "Add Event":
                            event_counter += 1

                            event_name = random.choice(event_names)
                            priority = random.randint(1, 5)

                            hour = 10 + (event_counter // 12)
                            minute = (event_counter * 5) % 60
                            scheduled_time = f"{hour:02d}:{minute:02d}"

                            add_event(event_heap, event_name, priority, scheduled_time)

                        elif label == "Process Event":
                            processed_event = process_event(event_heap)

                        elif label == "Reset":
                            event_heap = Heap()
                            processed_event = None
                            event_counter = 0

        clock.tick(60)  