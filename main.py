import pygame
import sys
import unittest

pygame.init()

from layout import draw_footer

from modules.Phase1 import data_structures_visualiser
from modules.Phase2 import graph_visualiser
from modules.Phase2.heap_visualiser import heap_visualization

# from modules.Phase2 import sorting_visualiser

from modules.Phase2 import sorting_module
from modules.Phase2 import heaps_module

from modules.Phase3 import puzzle_challenges_menu

WIDTH, HEIGHT = 800, 600
FOOTER_HEIGHT = 40
screen = pygame.display.set_mode((WIDTH, HEIGHT + FOOTER_HEIGHT))
pygame.display.set_caption("Algorithm Explorer")

FONT = pygame.font.SysFont(None, 32)
TITLE_FONT = pygame.font.SysFont(None, 42)
clock = pygame.time.Clock()


def draw_text(text, pos, title=False):
    if title:
        txt_surface = TITLE_FONT.render(text, True, (0, 0, 0))
    else:
        txt_surface = FONT.render(text, True, (0, 0, 0))
    text_rect = txt_surface.get_rect(center=pos)
    screen.blit(txt_surface, text_rect)


def main_menu():
    screen.fill((200, 200, 250))
    draw_text("Algorithm Explorer", (WIDTH // 2, 50), title = True)

    buttons = {
        'Data Structures': pygame.Rect(290, 100, 220, 50),
        'Sorting': pygame.Rect(290, 180, 220, 50),
        'Graph': pygame.Rect(290, 260, 220, 50),
        'Heap': pygame.Rect(290, 340, 220, 50),
        'Puzzle Challenges': pygame.Rect(290, 420, 220, 50),
        'Exit': pygame.Rect(290, 500, 220, 50),
    }

    for text, rect in buttons.items():
        pygame.draw.rect(screen, (150, 150, 200), rect)
        draw_text(text, rect.center)

    draw_footer(screen, "Main Menu")
    pygame.display.flip()
    return buttons


def main():
    if not run_auto_tests():
        print("Some tests failed. Please check before running the app.")
        return

    running = True
    current_module = None

    while running:
        if current_module is None:
            buttons = main_menu()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

                elif event.type == pygame.MOUSEBUTTONDOWN:
                    pos = event.pos
                    for name, rect in buttons.items():
                        if rect.collidepoint(pos):
                            if name == "Exit":
                                running = False
                            elif name == "Data Structures":
                                current_module = name
                            elif name == "Sorting":
                                current_module = name
                            elif name == "Graph":
                                current_module = name
                            elif name == "Heap":
                                current_module = name
                            elif name == "Puzzle Challenges":
                                current_module = name
                            else:
                                # Future modules here
                                pass

        else:
            try:
                if current_module == "Data Structures":
                    data_structures_visualiser.run(screen)
                elif current_module == "Sorting":
                    sorting_module.SortingModule(screen).run()
                elif current_module == "Graph":
                    graph_visualiser.graph_visualization(screen, FONT)
                elif current_module == "Heap":
                    heap_visualization(screen, FONT)
                elif current_module == "Puzzle Challenges":
                    puzzle_challenges_menu.run(screen)
                # add other modules here as needed
            except SystemExit:
                running = False
                break
            finally:
                current_module = None

        clock.tick(30)

    pygame.quit()
    sys.exit()


def run_auto_tests():
    loader = unittest.TestLoader()
    suite = loader.discover("tests")

    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    return result.wasSuccessful()


if __name__ == "__main__":
    main()
