import pygame
import random
from .sorting import SortingAlgorithms
from layout import draw_footer

WIDTH, HEIGHT = 800, 600
clock = pygame.time.Clock()


def sorting_visualization(screen, font):

    array_size = 30
    array = [random.randint(10, 350) for _ in range(array_size)]
    bar_width = WIDTH // array_size

    selected_algorithm = None
    sort_running = False

    descriptions = {
        "Bubble": "Bubble sort compares adjacent elements and swaps them if needed.",
        "Selection": "Selection sort finds the smallest element and swaps it into place.",
        "Merge": "Merge sort divides the list, sorts halves, and merges them."
    }

    buttons = {
        "Bubble": pygame.Rect(10, 10, 120, 40),
        "Selection": pygame.Rect(140, 10, 120, 40),
        "Merge": pygame.Rect(270, 10, 120, 40),
        "Start": pygame.Rect(400, 10, 120, 40),
        "Reset": pygame.Rect(530, 10, 120, 40),
    }

    running = True

    while running:
        screen.fill((115, 18, 133))

        draw_array(screen, array, bar_width)

        draw_buttons(screen, font, buttons)
        draw_description(screen, font, descriptions, selected_algorithm)
        draw_ui_text(screen, font)
        draw_footer(screen, "Sorting Visualiser")

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                return
            if event.type == pygame.MOUSEBUTTONDOWN:
                pos = event.pos
                for name, rect in buttons.items():
                    if rect.collidepoint(pos):
                        if name in ["Bubble", "Selection", "Merge"]:
                            selected_algorithm = name
                        elif name == "Start":
                            sort_running = True
                        elif name == "Reset":
                            array = [random.randint(10, 350) for _ in range(array_size)]
                            sort_running = False

        if sort_running and selected_algorithm:
            if selected_algorithm == "Bubble":
                animate_bubble_sort(screen, font, array, bar_width, buttons, descriptions, selected_algorithm)
            elif selected_algorithm == "Selection":
                animate_selection_sort(screen, font, array, buttons, descriptions, selected_algorithm, bar_width)
            elif selected_algorithm == "Merge":
                animate_merge_sort(screen, font, array, buttons, descriptions, selected_algorithm, bar_width)

            sort_running = False

        clock.tick(60)

def redraw_sort_screen(screen, font, array, bar_width, buttons, descriptions, selected_algorithm, highlights=None):
    screen.fill((115, 18, 133))
    draw_array(screen, array, bar_width, highlights)
    draw_buttons(screen, font, buttons)
    draw_description(screen, font, descriptions, selected_algorithm)
    draw_ui_text(screen, font)
    draw_footer(screen, "Sorting Visualiser")
    pygame.display.flip()

def draw_array(screen, array, bar_width, highlights=None):
    top_margin = 100
    x_offset = (WIDTH - len(array) * bar_width) // 2

    for i, val in enumerate(array):
        color = (100, 200, 250)

        if highlights:
            if i in highlights.get("compare", []):
                color = (255, 100, 100)
            if i in highlights.get("swap", []):
                color = (100, 255, 100)

        pygame.draw.rect(
            screen,
            color,
            (x_offset + i * bar_width, HEIGHT - val, bar_width - 2, val)
        )


def draw_buttons(screen, font, buttons):
    for text, rect in buttons.items():
        pygame.draw.rect(screen, (134, 240, 236), rect)
        pygame.draw.rect(screen, (0, 0, 0), rect, 2)
        label = font.render(text, True, (0, 0, 0))
        screen.blit(label, (rect.x + 10, rect.y + 10))


def draw_description(screen, font, descriptions, selected):
    if not selected:
        return
    text = descriptions[selected]
    lines = text.split("\n")
    y = 90
    for line in lines:
        label = font.render(line, True, (255, 255, 255))
        screen.blit(label, (10, y))
        y += font.get_height()


def draw_ui_text(screen, font):
    label = font.render("ESC: Return to menu", True, (25, 209, 203))
    screen.blit(label, (WIDTH - label.get_width() - 10, 60))


def animate_bubble_sort(screen, font, array, bar_width, buttons, descriptions, selected_algorithm):
    n = len(array)
    for i in range(n):
        for j in range(0, n - i - 1):
            draw_array(screen, array, bar_width, {"compare": [j, j + 1]})
            draw_footer(screen, "Sorting Visualiser")
            pygame.display.flip()

            redraw_sort_screen(screen, font, array, bar_width, buttons, descriptions, selected_algorithm,
                               {"compare": [j, j + 1]})
            pygame.time.wait(40)

            if array[j] > array[j + 1]:
                array[j], array[j + 1] = array[j + 1], array[j]

                redraw_sort_screen(screen, font, array, bar_width, buttons, descriptions, selected_algorithm,
                                   {"swap": [j, j + 1]})
                pygame.time.wait(40)

def animate_selection_sort(screen, font, array, buttons, descriptions, selected_algorithm, bar_width):
    n = len(array)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):

            redraw_sort_screen(screen, font, array, bar_width, buttons, descriptions, selected_algorithm,
                               {"compare": [j]})
            pygame.time.wait(40)

            if array[j] < array[min_idx]:
                min_idx = j

        array[i], array[min_idx] = array[min_idx], array[i]

        redraw_sort_screen(screen, font, array, bar_width, buttons, descriptions, selected_algorithm,
                           {"swap": [i]})
        pygame.time.wait(80)

def merge_sort_steps(arr):
    a = arr[:]
    n = len(a)
    width = 1

    while width < n:
        for i in range(0, n, 2 * width):
            left = a[i:i + width]
            right = a[i + width:i + 2 * width]

            merged = []
            i1 = i2 = 0

            while i1 < len(left) and i2 < len(right):
                if left[i1] <= right[i2]:
                    merged.append(left[i1])
                    i1 += 1
                else:
                    merged.append(right[i2])
                    i2 += 1

            merged.extend(left[i1:])
            merged.extend(right[i2:])

            a[i:i + len(merged)] = merged

            yield a[:]

        width *= 2

    yield a[:]


def animate_merge_sort(screen, font, array, buttons, descriptions, selected_algorithm, bar_width):
    for state in merge_sort_steps(array):
        array[:] = state
        redraw_sort_screen(screen, font, array, bar_width, buttons, descriptions, selected_algorithm)
        pygame.time.wait(100)

