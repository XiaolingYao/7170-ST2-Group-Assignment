import pygame
import sys

from .stack_visualiser import stack_visualization
from .queue_visualiser import queue_visualization
from .bst_visualiser import bst_visualization
from .linked_list_visualiser import linked_list_visualization

import unittest
from tests.test_stack import TestStack
from tests.test_queue import TestQueue

WIDTH, HEIGHT = 800, 600
clock = pygame.time.Clock()

# def run_stack_tests_in_console():
#     suite = unittest.TestLoader().loadTestsFromTestCase(TestStack)
#     runner = unittest.TextTestRunner(verbosity=2)
#     runner.run(suite)


# def run_queue_tests_in_console():
#     suite = unittest.TestLoader().loadTestsFromTestCase(TestQueue)
#     runner = unittest.TextTestRunner(verbosity=2)
#     runner.run(suite)

def run(screen):
    font = pygame.font.SysFont(None, 28)

    menu_items = [
        "Stack Visualization (press enter)",
        "Queue Visualization (press enter)",
        "Linked List Visualization (press enter)",
        "BST Visualization (press enter)",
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
                    if choice == "Stack Visualization (press enter)":
                        # run_stack_tests_in_console()
                        stack_visualization(screen, font)
                    elif choice == "Queue Visualization (press enter)":
                        # run_queue_tests_in_console()
                        queue_visualization(screen, font)
                    elif choice == "Linked List Visualization (press enter)":
                        linked_list_visualization(screen, font)
                    elif choice == "BST Visualization (press enter)":
                        bst_visualization(screen, font)
                    elif choice == "Back":
                        running = False

        clock.tick(30)
