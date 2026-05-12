import time
import pygame
import sys

from layout import draw_footer

WIDTH, HEIGHT = 800, 600
clock = pygame.time.Clock()

def dynamic_programming_puzzle(screen, font):
    running = True
    buttons = draw_buttons(screen, font)

    while running:
        screen.fill((240, 240, 240))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False

        buttons = draw_buttons(screen, font)

        draw_footer(screen, "Puzzle Game - Dynamic Programming Puzzle")
        pygame.display.flip()
        clock.tick(60)


def draw_buttons(screen, font):
    buttons = {}
    info_text = font.render("ESC: Return to menu", True, (100, 100, 100))
    screen.blit(info_text, (550, 20))
    return buttons