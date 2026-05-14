import pygame
import sys

from modules.Phase1.queue import Queue
from layout import draw_footer

WIDTH, HEIGHT = 800, 600
clock = pygame.time.Clock()

BLOCK_WIDTH, BLOCK_HEIGHT = 200, 40
START_X = (WIDTH - BLOCK_WIDTH) // 2
BASE_Y = HEIGHT - BLOCK_HEIGHT * 2 - 20

def queue_visualization(screen, font):
    queue = Queue()
    counter = 1
    current_action = None
    buttons = draw_queue(screen, font, queue)
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
            elif event.type == pygame.MOUSEBUTTONDOWN and current_action is None:
                pos = event.pos
                for name, rect in buttons.items():
                    if rect.collidepoint(pos):
                        current_action = name

        if current_action is None:
            buttons = draw_queue(screen, font, queue)
        else:
            if current_action == 'Enqueue':
                animate_enqueue(screen, font, counter, queue)
                queue.enqueue(counter)
                counter += 1
                current_action = None
            elif current_action == 'Dequeue':
                if queue and not queue.is_empty():
                    animate_dequeue(screen, font, queue)
                    queue.dequeue()
                current_action = None

        draw_queue(screen, font, queue)

        draw_footer(screen, "Visualiser for Queue")
        pygame.display.flip()
        clock.tick(30)


def draw_queue(screen, font, queue):
    screen.fill((240, 240, 240))
    for i, val in enumerate(queue._data):
        rect = pygame.Rect(START_X, BASE_Y - i * (BLOCK_HEIGHT + 5), BLOCK_WIDTH, BLOCK_HEIGHT)
        pygame.draw.rect(screen, (100, 150, 250), rect)
        text = font.render(str(val), True, (0, 0, 0))
        text_rect = text.get_rect(center=rect.center)
        screen.blit(text, text_rect)

    buttons = {
        'Enqueue': pygame.Rect(100, 20, 100, 40),
        'Dequeue': pygame.Rect(300, 20, 100, 40)}
    for text, rect in buttons.items():
        pygame.draw.rect(screen, (21, 35, 74), rect, border_radius=6)
        pygame.draw.rect(screen, (0, 0, 0), rect, 1, border_radius=6)
        text = font.render(text, True, (255, 255, 255))
        text_rect = text.get_rect(center=rect.center)
        screen.blit(text, text_rect)

    info_text = font.render("ESC: Return to menu", True, (120, 120, 120))
    screen.blit(info_text, (550, 20))

    return buttons


def animate_enqueue(screen, font, value, queue):
    target_y = BASE_Y - queue.size() * (BLOCK_HEIGHT + 5)
    y = -BLOCK_HEIGHT

    while y < target_y:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
        draw_queue(screen, font, queue)

        rect = pygame.Rect(START_X, y, BLOCK_WIDTH, BLOCK_HEIGHT)
        pygame.draw.rect(screen, (100, 150, 250), rect)
        text = font.render(str(value), True, (0, 0, 0))
        text_rect = text.get_rect(center=rect.center)
        screen.blit(text, text_rect)

        draw_footer(screen, "Visualiser for Queue")
        pygame.display.flip()

        y += 8
        clock.tick(60)


def animate_dequeue(screen, font, queue):
    if not queue:
        return

    if queue.is_empty():
        return

    value = queue.peek()
    y = BASE_Y

    while y < HEIGHT:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        screen.fill((240, 240, 240))
        for i, val in enumerate(list(queue._data)[1:], start=1):
            rect = pygame.Rect(START_X, BASE_Y - i * (BLOCK_HEIGHT + 5), BLOCK_WIDTH, BLOCK_HEIGHT)
            pygame.draw.rect(screen, (100, 150, 250), rect)
            text = font.render(str(val), True, (0, 0, 0))
            text_rect = text.get_rect(center=rect.center)
            screen.blit(text, text_rect)

        buttons = {
            'Enqueue': pygame.Rect(100, 20, 100, 40),
            'Dequeue': pygame.Rect(300, 20, 100, 40)}
        for text, rect in buttons.items():
            pygame.draw.rect(screen, (21, 35, 74), rect, border_radius=6)
            pygame.draw.rect(screen, (0, 0, 0), rect, 1, border_radius=6)
            text = font.render(text, True, (255, 255, 255))
            text_rect = text.get_rect(center=rect.center)
            screen.blit(text, text_rect)
        info_text = font.render("ESC: Return to menu", True, (120, 120, 120))
        screen.blit(info_text, (550, 20))

        # The moving block
        moving_rect = pygame.Rect(START_X, y, BLOCK_WIDTH, BLOCK_HEIGHT)
        pygame.draw.rect(screen, (100, 150, 250), moving_rect)
        text = font.render(str(value), True, (0, 0, 0))
        text_rect = text.get_rect(center=moving_rect.center)
        screen.blit(text, text_rect)

        draw_footer(screen, "Visualiser for Queue")
        pygame.display.flip()

        y += 8
        clock.tick(60)