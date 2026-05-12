#==task_2_3.py==
import pygame
import random

class Button:
    def __init__(self, x, y, w, h, text, font):
        self.rect = pygame.Rect(x, y, w, h)
        self.text = text
        self.font = font
        self.click_response = False

    def draw(self, screen):
        if self.click_response:
            # color when clicked
            color = (202, 255, 253)
        else:
            # resting color
            color = (134, 240, 236)

        pygame.draw.rect(screen, color, self.rect)
        pygame.draw.rect(screen, (0, 0, 0), self.rect, 2)

        label = self.font.render(self.text, True, (0, 0, 0))
        label_rect = label.get_rect(center=self.rect.center)
        screen.blit(label, label_rect)

    def is_clicked(self, pos):
        return self.rect.collidepoint(pos)

class SortingModule:

    def __init__(self, screen):
        self.screen = pygame.display.set_mode((800, 600))
        self.width = screen.get_width()
        self.height = screen.get_height()
        self.font = pygame.font.SysFont(None, 24)

        self.array_size = 30
        self.array = [random.randint(10, 350) for _ in range(self.array_size)]
        self.bar_width = self.width // self.array_size

        self.descriptions = {
            "Bubble": "Bubble sort compares elements that are next to each other in the list, and swaps them \nif they're in the wrong order",
            "Selection": "Selection sort chooses the smallest/biggest elements from the unsorted elements, \nand swaps with the first unsorted element.",
            "Merge": "Merge sort divides the set, sorts the two halves, and then merges it back together."
        }

        self.selected_algorithm = None
        self.sort_running = False

        self.buttons = [
            Button(10, 10, 120, 40, "Bubble", self.font),
            Button(140, 10, 120, 40, "Selection", self.font),
            Button(270, 10, 120, 40, "Merge", self.font),
            Button(400, 10, 120, 40, "Start", self.font),
            Button(530, 10, 120, 40, "Reset", self.font)
        ]

    def draw_description_box(self):
        text = self.descriptions.get(self.selected_algorithm, "")
        if not text:
            return

        padding = 10

        lines = text.split("\n")
        max_width = max(self.font.size(line)[0] for line in lines)
        total_height = len(lines) * self.font.get_height()

        box_rect = pygame.Rect(
            10,
            90,
            max_width + padding * 2,
            total_height + padding * 2
        )

        for i, line in enumerate(lines):
            label = self.font.render(line, True, (255, 255, 255))
            self.screen.blit(label, (box_rect.x + padding, box_rect.y + padding + i * self.font.get_height()))

    def draw_buttons(self):
        for button in self.buttons:
            button.draw(self.screen)

    def draw_ui_text(self):
        label = self.font.render("ESC: Return to menu", True, (25, 209, 203))
        self.screen.blit(label, (self.width - label.get_width() - 10, 60))


    def draw_array(self, color_positions=None):
        self.screen.fill((115, 18, 133))
        top_margin = 100
        total_width = self.array_size * self.bar_width
        x_offset = (self.width - total_width) // 2

        for i, val in enumerate(self.array):
            # aqua
            color = (100, 200, 250)
            if color_positions and i in color_positions.get('compare', []):
                # red
                color = (255, 100, 100)
            if color_positions and i in color_positions.get('swap', []):
                #green
                color = (100, 255, 100)

            pygame.draw.rect(
                self.screen,
                color,
                (
                    x_offset + i * self.bar_width,
                    top_margin + (self.height - top_margin - val),
                    self.bar_width - 2,
                    val
                )
            )

        self.draw_ui_text()
        self.draw_buttons()
        self.draw_description_box()
        for button in self.buttons:
            button.pressed = False
        pygame.display.flip()

    def handle_button_click(self, pos):
        for button in self.buttons:
            if button.is_clicked(pos):
                button.click_response = True

                text = button.text

                if text in ["Bubble", "Selection", "Merge"]:
                    self.selected_algorithm = text

                elif text == "Start":
                    self.sort_running = True

                elif text == "Reset":
                    self.reset()


    def bubble_sort_visualize(self):
        n = len(self.array)
        for i in range(n):
            for j in range(0, n - i - 1):
                self.draw_array({'compare': [j, j + 1], 'swap': []})
                pygame.time.wait(50)

                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        return
                    if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                        return

                if self.array[j] > self.array[j + 1]:
                    self.array[j], self.array[j + 1] = self.array[j + 1], self.array[j]
                    self.draw_array({'compare': [], 'swap': [j, j + 1]})
                    pygame.time.wait(50)

        self.draw_array()

    def selection_sort_visualize(self):
        n = len(self.array)

        for i in range(n):
            min_idx = i

            # highlight the current index
            self.draw_array({'compare': [i], 'swap': []})
            pygame.time.wait(80)

            for j in range(i + 1, n):

                # highlight the element being compared AND the current min
                self.draw_array({'compare': [j], 'swap': [min_idx]})
                pygame.time.wait(80)

                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        return
                    if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                        return

                if self.array[j] < self.array[min_idx]:
                    min_idx = j

                    # highlight the new min index
                    self.draw_array({'compare': [], 'swap': [min_idx]})
                    pygame.time.wait(80)

            # swap the found minimum with the current index
            if min_idx != i:
                self.array[i], self.array[min_idx] = self.array[min_idx], self.array[i]

                # highlight the swap
                self.draw_array({'compare': [], 'swap': [i, min_idx]})
                pygame.time.wait(120)

        self.draw_array()

    def _merge_sort(self, left, right):
        if left >= right:
            return

        mid = (left + right) // 2

        # visualisation of split
        self.draw_array({'compare': list(range(left, right + 1))})
        pygame.time.wait(150)

        # recursive sort for left half
        self._merge_sort(left, mid)

        # recursive sort for right half
        self._merge_sort(mid + 1, right)

        # merge the two halves
        self._merge(left, mid, right)

    def _merge(self, left, mid, right):
        left_part = self.array[left:mid + 1]
        right_part = self.array[mid + 1:right + 1]

        i = j = 0
        k = left

        while i < len(left_part) and j < len(right_part):

            # highlighting the elements being compared
            self.draw_array({'compare': [k], 'swap': []})
            pygame.time.wait(120)

            # Allow the esc exit
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return
                if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                    return

            if left_part[i] <= right_part[j]:
                self.array[k] = left_part[i]
                i += 1
            else:
                self.array[k] = right_part[j]
                j += 1

            # Highlight the updated position in green
            self.draw_array({'swap': [k]})
            pygame.time.wait(120)

            k += 1

        # Copy the remaining left elements
        while i < len(left_part):
            self.array[k] = left_part[i]
            i += 1

            self.draw_array({'swap': [k]})
            pygame.time.wait(120)

            k += 1

        while j < len(right_part):
            self.array[k] = right_part[j]
            j += 1

            self.draw_array({'swap': [k]})
            pygame.time.wait(120)

            k += 1


    def merge_sort_visualize(self):
        self._merge_sort(0, len(self.array) - 1)
        self.draw_array()

    def run(self):
        running = True

        while running:
            self.draw_array()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return
                if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                    return
                if event.type == pygame.MOUSEBUTTONDOWN:
                    self.handle_button_click(event.pos)

            if self.sort_running:
                if self.selected_algorithm == "Bubble":
                    self.bubble_sort_visualize()
                elif self.selected_algorithm == "Selection":
                    self.selection_sort_visualize()
                elif self.selected_algorithm == "Merge":
                    self.merge_sort_visualize()

                self.sort_running = False

            pygame.time.wait(10)

    def reset(self):
        self.array = [random.randint(10, 350) for _ in range(self.array_size)]
        self.sort_running = False
        self.draw_array()
