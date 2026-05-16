import pygame
import sys
import heapq
import random
from layout import draw_footer

WIDTH, HEIGHT = 800, 600
clock = pygame.time.Clock()


def add_event(event_queue, event_name, priority, scheduled_time):
    # Heap stores events by priority first, then time.
    # Lower priority number means the event is more urgent.
    heapq.heappush(event_queue, (priority, scheduled_time, event_name))


def process_event(event_queue):
    if len(event_queue) == 0:
        return None
    return heapq.heappop(event_queue)


def event_queue_simulator(screen, font):
    event_queue = []
    processed_event = None
    event_counter = 0

    event_names = ["Email", "Meeting", "Task", "Phone Call", "Reminder", "Security Alert"]

    buttons = {
        "Add Event": pygame.Rect(40, 70, 170, 40),
        "Process Event": pygame.Rect(230, 70, 190, 40),
        "Reset": pygame.Rect(440, 70, 150, 40),
    }

    running = True

    while running:
        screen.fill((240, 240, 240))

        title = font.render("Event Queue Simulator - Heap Priority Queue", True, (0, 0, 0))
        screen.blit(title, (40, 25))

        esc_text = font.render("ESC: Return to menu", True, (100, 100, 100))
        screen.blit(esc_text, (560, 25))

        for label, rect in buttons.items():
            pygame.draw.rect(screen, (21, 35, 74), rect, border_radius=6)
            pygame.draw.rect(screen, (255, 255, 255), rect, 2, border_radius=6)

            text = font.render(label, True, (255, 255, 255))
            screen.blit(text, text.get_rect(center=rect.center))

        queue_title = font.render("Scheduled Events (priority + time):", True, (0, 0, 0))
        screen.blit(queue_title, (40, 140))

        if len(event_queue) == 0:
            empty_text = font.render("No events in queue.", True, (120, 120, 120))
            screen.blit(empty_text, (40, 180))
        else:
            # Heap is shown in sorted order so it is easy to understand visually.
            for i, event_item in enumerate(sorted(event_queue)[:7]):
                priority, scheduled_time, event_name = event_item

                box = pygame.Rect(40, 180 + i * 45, 450, 35)
                pygame.draw.rect(screen, (180, 220, 255), box)
                pygame.draw.rect(screen, (0, 0, 0), box, 1)

                event_text = font.render(
                    f"Priority {priority} | Time {scheduled_time} | {event_name}",
                    True,
                    (0, 0, 0)
                )
                screen.blit(event_text, (50, 188 + i * 45))

        explanation = [
            "This simulator uses a heap priority queue.",
            "Events are scheduled using priority and time.",
            "Lower priority numbers are processed first.",
            "If priority is same, earlier time is processed first."
        ]

        for i, line in enumerate(explanation):
            line_text = font.render(line, True, (60, 60, 60))
            screen.blit(line_text, (510, 160 + i * 35))

        if processed_event is not None:
            priority, scheduled_time, event_name = processed_event
            processed_text = font.render(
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

                            # Simple simulated schedule time.
                            # Each new event is scheduled 5 minutes after the previous one.
                            hour = 10 + (event_counter // 12)
                            minute = (event_counter * 5) % 60
                            scheduled_time = f"{hour:02d}:{minute:02d}"

                            add_event(event_queue, event_name, priority, scheduled_time)

                        elif label == "Process Event":
                            processed_event = process_event(event_queue)

                        elif label == "Reset":
                            event_queue = []
                            processed_event = None
                            event_counter = 0

        clock.tick(60)  