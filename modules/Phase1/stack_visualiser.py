import pygame
import sys
from modules.Phase1.stack import Stack

WIDTH, HEIGHT = 800, 600
clock = pygame.time.Clock()

BLOCK_WIDTH, BLOCK_HEIGHT = 200, 40
START_X = (WIDTH - BLOCK_WIDTH) // 2
BASE_Y = HEIGHT - BLOCK_HEIGHT - 20

def stack_visualization(screen, font):
    stack = Stack()
    counter = 1
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    stack.push(counter)
                    counter += 1
                elif event.key == pygame.K_BACKSPACE and not stack.is_empty():
                    stack.pop()
                elif event.key == pygame.K_ESCAPE:
                    running = False

        screen.fill((50, 50, 50))
        for i, val in enumerate(stack._data):
            rect = pygame.Rect(START_X, BASE_Y - i * (BLOCK_HEIGHT + 5), BLOCK_WIDTH, BLOCK_HEIGHT)
            pygame.draw.rect(screen, (100, 150, 250), rect)
            text = font.render(str(val), True, (0, 0, 0))
            text_rect = text.get_rect(center=rect.center)
            screen.blit(text, text_rect)

        info_text = font.render("SPACE: Push, BACKSPACE: Pop, ESC: Return to menu", True, (200, 200, 200))
        screen.blit(info_text, (10, 10))

        pygame.display.flip()
        clock.tick(30)