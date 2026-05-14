import pygame
import sys

from modules.Phase1.stack import Stack
from layout import draw_footer

WIDTH, HEIGHT = 800, 600
clock = pygame.time.Clock()

BLOCK_WIDTH, BLOCK_HEIGHT = 200, 40
START_X = (WIDTH - BLOCK_WIDTH) // 2
BASE_Y = HEIGHT - BLOCK_HEIGHT * 2 - 20

def stack_visualization(screen, font):
    stack = Stack()
    counter = 1
    current_action = None
    buttons = draw_stack(screen, font, stack)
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
            buttons = draw_stack(screen, font, stack)
        else:
            if current_action == 'Push':
                animate_push(screen, font, counter, stack)
                stack.push(counter)
                counter += 1
                current_action = None
            elif current_action == 'Pop':
                if stack and not stack.is_empty():
                    animate_pop(screen, font, stack)
                    stack.pop()
                current_action = None

        draw_stack(screen, font, stack)
        draw_footer(screen, "Visualiser for Stack")
        pygame.display.flip()
        clock.tick(30)


def draw_stack(screen, font, stack):
    screen.fill((240, 240, 240))
    for i, val in enumerate(stack._data):
        rect = pygame.Rect(START_X, BASE_Y - i * (BLOCK_HEIGHT + 5), BLOCK_WIDTH, BLOCK_HEIGHT)
        pygame.draw.rect(screen, (100, 150, 250), rect)
        text = font.render(str(val), True, (0, 0, 0))
        text_rect = text.get_rect(center=rect.center)
        screen.blit(text, text_rect)

    buttons = {
        'Push': pygame.Rect(100, 20, 100, 40),
        'Pop': pygame.Rect(300, 20, 100, 40)}
    for text, rect in buttons.items():
        pygame.draw.rect(screen, (21, 35, 74), rect, border_radius=6)
        pygame.draw.rect(screen, (0, 0, 0), rect, 1, border_radius=6)
        text = font.render(text, True, (255, 255, 255))
        text_rect = text.get_rect(center=rect.center)
        screen.blit(text, text_rect)
    info_text = font.render("ESC: Return to menu", True, (120, 120, 120))
    screen.blit(info_text, (550, 20))

    return buttons


def animate_push(screen, font, value, stack):
    target_y = BASE_Y - stack.size() * (BLOCK_HEIGHT + 5)
    y = -BLOCK_HEIGHT

    while y < target_y:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
        draw_stack(screen, font, stack)

        rect = pygame.Rect(START_X, y, BLOCK_WIDTH, BLOCK_HEIGHT)
        pygame.draw.rect(screen, (100, 150, 250), rect)
        text = font.render(str(value), True, (0, 0, 0))
        text_rect = text.get_rect(center=rect.center)
        screen.blit(text, text_rect)

        draw_footer(screen, "Visualiser for Stack")
        pygame.display.flip()

        y += 8
        clock.tick(60)


def animate_pop(screen, font, stack):
    if not stack:
        return

    if stack.is_empty():
        return

    value = stack.peek()
    y = BASE_Y - (stack.size() - 1) * (BLOCK_HEIGHT + 5)

    while y > -(BLOCK_HEIGHT + 5):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        screen.fill((240, 240, 240))
        for i, val in enumerate(list(stack._data)[:-1]):
            rect = pygame.Rect(START_X, BASE_Y - i * (BLOCK_HEIGHT + 5), BLOCK_WIDTH, BLOCK_HEIGHT)
            pygame.draw.rect(screen, (100, 150, 250), rect)
            text = font.render(str(val), True, (0, 0, 0))
            text_rect = text.get_rect(center=rect.center)
            screen.blit(text, text_rect)

        buttons = {
            'Push': pygame.Rect(100, 20, 100, 40),
            'Pop': pygame.Rect(300, 20, 100, 40)}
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

        draw_footer(screen, "Visualiser for Stack")
        pygame.display.flip()

        y -= 8
        clock.tick(60)