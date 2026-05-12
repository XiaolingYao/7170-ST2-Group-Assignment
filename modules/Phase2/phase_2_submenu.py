import pygame
import sys

# from .stack_visualiser import stack_visualization
# from .queue_visualiser import queue_visualization
# from .bst_visualiser import bst_visualization
from modules.Phase2 import sorting_module
from modules.Phase2 import heaps_module
from modules.Phase2 import graph_module

import unittest
# from tests.test_stack import TestStack
# from tests.test_queue import TestQueue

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
        "Sorting Module (press enter)",
        "Graphs Module (press enter)",
        "Heaps Module (press enter)",
        "Back"
    ]
    selected = 0
    running = True

    while running:
        screen.fill((200, 200, 250))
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
                    if choice == "Sorting Module (press enter)":
                        module = sorting_module.SortingModule(screen)
                        module.run()
                    elif choice == "Graphs Module (press enter)":
                        module = graph_module.GraphModule(screen)
                        module.run()
                    elif choice =="Heaps Module (press enter)":
                        module = heaps_module.HeapModule(screen)
                        module.run()
                    elif choice == "Back":
                        running = False

        clock.tick(30)
