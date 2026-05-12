import time
import pygame
import sys

from modules.Phase1.single_linked_list import SinglyLinkedList
from modules.Phase1.double_linked_list import DoublyLinkedList
from layout import draw_footer

WIDTH, HEIGHT = 800, 600
clock = pygame.time.Clock()
ROOT_X, ROOT_Y = WIDTH // 2, 200

BLOCK_WIDTH, BLOCK_HEIGHT = 50, 40

def linked_list_visualization(screen, font):
    running = True
    insert_value, insert_index, delete_value = "", "", ""
    is_single = True
    linked_list = SinglyLinkedList()
    values = [5, 4, 3, 2, 1]
    for v in values:
        linked_list.insert_at_index(v, 0)
    hint_message = ""
    active_box = None
    current_action = None
    buttons, input_boxes = draw_buttons(screen, font, insert_value, insert_index, delete_value, is_single)

    while running:
        screen.fill((240, 240, 240))
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN and current_action is None:
                active_box = None
                # Input box click
                for name, data in input_boxes.items():
                    if data["rect"].collidepoint(event.pos):
                        active_box = name
                # Button click
                for name, rect in buttons.items():
                    if rect.collidepoint(event.pos):
                        current_action = name
                        active_box = None
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif active_box == "insert_value":
                    if event.key == pygame.K_BACKSPACE:
                        insert_value = insert_value[:-1]
                    else:
                        insert_value += event.unicode
                elif active_box == "insert_index":
                    if event.key == pygame.K_BACKSPACE:
                        insert_index = insert_index[:-1]
                    else:
                        insert_index += event.unicode
                elif active_box == "delete_value":
                    if event.key == pygame.K_BACKSPACE:
                        delete_value = delete_value[:-1]
                    else:
                        delete_value += event.unicode
        buttons, input_boxes = draw_buttons(screen, font, insert_value, insert_index, delete_value, is_single)
        if current_action:
            if current_action == 'Single':
                if not is_single:
                    linked_list = SinglyLinkedList()
                    values = [5, 4, 3, 2, 1]
                    for v in values:
                        linked_list.insert_at_index(v, 0)
                    is_single = True
                    hint_message = "Singly Linked List selected, a new singly linked list is generated."
            elif current_action == 'Double':
                if is_single:
                    linked_list = DoublyLinkedList()
                    values = [5, 4, 3, 2, 1]
                    for v in values:
                        linked_list.insert_at_index(v, 0)
                    is_single = False
                    hint_message = "Doubly Linked List selected, a new doubly linked list is generated."
            elif current_action == 'Insert':
                try:
                    value = int(insert_value)
                    index = int(insert_index)
                    result = linked_list.insert_at_index(value, index)
                    if result:
                        hint_message = f"{value} is inserted at index {index}."
                    else:
                        hint_message = f"Insert failed, index {index} is invalid."
                    insert_value, insert_index = "", ""
                except ValueError:
                    insert_value, insert_index = "", ""
            elif current_action == 'Delete':
                try:
                    value = int(delete_value)
                    result = linked_list.delete_value(value)
                    if result:
                        hint_message = f"{value} is deleted."
                    else:
                        hint_message = f"{value} not found."
                    delete_value = ""
                except ValueError:
                    delete_value = ""
            elif current_action == 'Reverse':
                if linked_list.head is None:
                    hint_message = "The list is empty. Nothing to reverse."
                else:
                    linked_list.reverse()
                    hint_message = "The linked list is reversed."
            current_action = None

        draw_linked_list(screen, font, linked_list, is_single)
        draw_hint(screen, font, hint_message)
        draw_footer(screen, "Visualiser for Double/Single Linked List")
        pygame.display.flip()
        clock.tick(60)

def draw_linked_list(screen, font, linked_list, is_single):
    current = linked_list.head
    x = 50
    y = 350
    while current:
        draw_node(screen, font, x, y, current.value)
        if current.next:
            start = (x + BLOCK_WIDTH, y)
            end = (x + 80, y)
            draw_line(screen, start, end, is_single)
        x += 80
        current = current.next

def draw_node(screen, font, x, y, value, highlight = False):
    # color = (255, 150, 150) if highlight else (100, 200, 250) - not in use but leave for potential edits
    if highlight:
        color = (255, 150, 150)
    else:
        color = (100, 200, 250)
    pygame.draw.rect(screen, color, (x, y, BLOCK_WIDTH, BLOCK_HEIGHT))
    text = font.render(str(value), True, (0, 0, 0))
    text_rect = text.get_rect(center=(x + BLOCK_WIDTH // 2, y + BLOCK_HEIGHT // 2))
    screen.blit(text, text_rect)

def draw_line(screen, start_pos, end_pos, is_single):
    start_x = start_pos[0]
    start_y = start_pos[1]
    end_x = end_pos[0]
    end_y = end_pos[1]
    if is_single:
        pygame.draw.line(screen, (0, 0, 0),
                         (start_x, start_y + BLOCK_HEIGHT // 2),
                         (end_x, end_y + BLOCK_HEIGHT // 2), 2)
        draw_arrow(screen, (0, 0, 0),
                   (end_x - 5, end_y + BLOCK_HEIGHT // 2),
                   (end_x, end_y + BLOCK_HEIGHT // 2))
    elif not is_single:
        pygame.draw.line(screen, (0, 0, 0),
                         (start_x, start_y + BLOCK_HEIGHT // 3),
                         (end_x, end_y + BLOCK_HEIGHT // 3), 2)
        draw_arrow(screen, (0, 0, 0),
                   (end_x - 5, end_y + BLOCK_HEIGHT // 3),
                   (end_x, end_y + BLOCK_HEIGHT // 3))
        pygame.draw.line(screen, (0, 0, 0),
                         (start_x, start_y + 2 * BLOCK_HEIGHT // 3),
                         (end_x, end_y + 2 * BLOCK_HEIGHT // 3), 2)
        draw_arrow(screen, (0, 0, 0),
                   (start_x + 5, start_y + 2 * BLOCK_HEIGHT // 3),
                   (start_x, start_y + 2 * BLOCK_HEIGHT // 3))

def draw_arrow(screen, color, start, end, width=2):
    arrow_size = 6
    x1, y1 = start
    x2, y2 = end
    dx = x2 - x1
    dy = y2 - y1
    length = (dx**2 + dy**2) ** 0.5
    if length == 0:
        return

    dx /= length
    dy /= length
    px = -dy
    py = dx
    arrow_p1 = (x2, y2)
    arrow_p2 = (x2 - dx * arrow_size + px * arrow_size,
                y2 - dy * arrow_size + py * arrow_size)
    arrow_p3 = (x2 - dx * arrow_size - px * arrow_size,
                y2 - dy * arrow_size - py * arrow_size)
    pygame.draw.polygon(screen, color, [arrow_p1, arrow_p2, arrow_p3])

def draw_buttons(screen, font, insert_value, insert_index, delete_value, is_single):
    buttons = {}

    base_x = 50
    base_y = 60
    row_gap = 50 # button height = 40

    # Select type
    y1 = base_y

    label = font.render("Select the Linked List Type (Active in Green):", True, (0, 0, 0))
    screen.blit(label, (base_x, y1))
    buttons['Single'] = pygame.Rect(base_x + 430, y1 - 10, 130, 40)
    buttons['Double'] = pygame.Rect(base_x + 570, y1 - 10, 130, 40)

    # Insert
    y2 = base_y + row_gap

    label = font.render("Insert value", True, (0, 0, 0))
    screen.blit(label, (base_x, y2))
    insert_value_box = pygame.Rect(base_x + 115, y2 - 10, 100, 40)
    label = font.render("at index", True, (0, 0, 0))
    screen.blit(label, (base_x + 225, y2))
    insert_index_box = pygame.Rect(base_x + 305, y2 - 10, 80, 40)
    buttons['Insert'] = pygame.Rect(base_x + 405, y2 - 10, 100, 40)

    # Delete
    y3 = base_y + row_gap * 2
    label = font.render("Delete value", True, (0, 0, 0))
    screen.blit(label, (base_x, y3))
    delete_value_box = pygame.Rect(base_x + 130, y3 - 10, 100, 40)
    buttons['Delete'] = pygame.Rect(base_x + 250, y3 - 10, 100, 40)

    # Reverse
    y4 = base_y + row_gap * 3
    label = font.render("Reverse the list:", True, (0, 0, 0))
    screen.blit(label, (base_x, y4))
    buttons['Reverse'] = pygame.Rect(base_x + 170, y4 - 10, 120, 40)

    # Draw input boxes
    input_boxes = {
        "insert_value": {
            "rect": insert_value_box,
            "text": insert_value
        },
        "insert_index": {
            "rect": insert_index_box,
            "text": insert_index
        },
        "delete_value": {
            "rect": delete_value_box,
            "text": delete_value
        }
    }

    for key, value in input_boxes.items():
        rect = value["rect"]
        text_value = value["text"]
        pygame.draw.rect(screen, (255, 255, 255), rect)
        pygame.draw.rect(screen, (0, 0, 0), rect, 1)

        txt = font.render(text_value, True, (0, 0, 0))
        screen.blit(txt, txt.get_rect(center=rect.center))

    # Buttons with highlight (green) of active type
    colors = {
        'Single': (22, 166, 65) if is_single else (160, 160, 160),
        'Double': (22, 166, 65) if not is_single else (160, 160, 160),
        'Insert': (21, 35, 74),
        'Delete': (21, 35, 74),
        'Reverse': (21, 35, 74)
    }

    for text, rect in buttons.items():
        pygame.draw.rect(screen, colors[text], rect, border_radius=6)
        pygame.draw.rect(screen, (255, 255, 255), rect, 2, border_radius=6)

        txt = font.render(text, True, (255, 255, 255))
        screen.blit(txt, txt.get_rect(center=rect.center))

    # exit
    info = font.render("ESC: Return to menu", True, (120, 120, 120))
    screen.blit(info, (550, 20))

    return buttons, input_boxes

def draw_hint(screen, font, hint_message):
    if hint_message:
        hint_text = font.render(hint_message, True, (130, 140, 129))
        screen.blit(hint_text, (50, HEIGHT - 100))