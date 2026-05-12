import pygame
import sys

from .event_queue_simulator import event_queue_simulator
from .pathfinding_puzzle import pathfinding_puzzle
from .dynamic_programming_puzzle import dynamic_programming_puzzle
from layout import draw_footer

WIDTH, HEIGHT = 800, 600
clock = pygame.time.Clock()

def run(screen):
    font = pygame.font.SysFont(None, 28)

    menu_items = [
        "Pathfinding Puzzle (press enter)",
        "Event Queue Simulator (press enter)",
        "Dynamic Programming Puzzle (press enter)",
        "Back"
    ]
    selected = 0
    running = True

    while running:
        screen.fill((220, 220, 220))
        for i, item in enumerate(menu_items):
            color = (255, 0, 0) if i == selected else (0, 0, 0)
            text = font.render(item, True, color)
            screen.blit(text, (100, 100 + i * 40))

        draw_footer(screen, "Puzzle Challenges Menu")
        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_DOWN:
                    selected = (selected + 1) % len(menu_items)
                elif event.key == pygame.K_UP:
                    selected = (selected - 1) % len(menu_items)
                elif event.key == pygame.K_RETURN:
                    choice = menu_items[selected]
                    if choice == "Pathfinding Puzzle (press enter)":
                        pathfinding_puzzle(screen, font)
                    elif choice == "Event Queue Simulator (press enter)":
                        event_queue_simulator(screen, font)
                    elif choice == "Dynamic Programming Puzzle (press enter)":
                        dynamic_programming_puzzle(screen, font)
                    elif choice == "Back":
                        running = False

        clock.tick(30)
