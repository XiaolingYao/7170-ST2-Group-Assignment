import time
import pygame
import sys

from modules.Phase1.bst import BST
from layout import draw_footer

WIDTH, HEIGHT = 800, 600
clock = pygame.time.Clock()
ROOT_X, ROOT_Y = WIDTH // 2, 200

NODE_RADIUS = 20

def bst_visualization(screen, font):
    bst = BST()
    values = [50, 30, 70, 20, 40, 60, 80]
    for v in values:
        bst.insert(v)

    running = True
    highlight_idx = 0
    highlight_done = False
    highlight_type = False
    traversal_nodes = []
    input_text = ""
    current_action = None
    buttons = draw_buttons(screen, font, input_text)

    while running:
        screen.fill((240, 240, 240))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_BACKSPACE:
                    input_text = input_text[:-1]
                else:
                    input_text += event.unicode

            elif event.type == pygame.MOUSEBUTTONDOWN and current_action is None:
                pos = event.pos
                for name, rect in buttons.items():
                    if rect.collidepoint(pos):
                        current_action = name

        buttons = draw_buttons(screen, font, input_text)

        if current_action:
            if current_action == 'Insert':
                try:
                    target = int(input_text)
                    bst.insert(target)
                    input_text = ""
                except ValueError:
                    input_text = ""
            elif current_action == 'Delete':
                try:
                    target = int(input_text)
                    bst.delete(target)
                    input_text = ""
                except ValueError:
                    input_text = ""
            elif current_action == 'In Order':
                traversal_nodes = bst.inorder()
                highlight_done = False
                highlight_idx = 0
                highlight_type = 1
            elif current_action == 'Pre Order':
                traversal_nodes = bst.preorder()
                highlight_done = False
                highlight_idx = 0
                highlight_type = 2
            elif current_action == 'Post Order':
                traversal_nodes = bst.postorder()
                highlight_done = False
                highlight_idx = 0
                highlight_type = 3

            current_action = None

        nodes_pos = draw_tree(screen, font, bst.root, ROOT_X, ROOT_Y, 150)

        if not highlight_done and highlight_idx < len(traversal_nodes):
            node = traversal_nodes[highlight_idx]

            if node in nodes_pos:
                draw_node(screen, font, *nodes_pos[node], node.value, highlight=highlight_type)

            draw_footer(screen, "Visualiser for Binary Search Tree")
            pygame.display.flip()
            time.sleep(0.5)
            highlight_idx += 1
            if highlight_idx >= len(traversal_nodes):
                highlight_done = True

        draw_footer(screen, "Visualiser for Binary Search Tree")
        pygame.display.flip()
        clock.tick(60)

def draw_node(screen, font, x, y, value, highlight = False):
    # color = (255, 150, 150) if highlight else (100, 200, 250)
    if highlight == 1:
        color = (255, 150, 150)
    elif highlight == 2:
        color = (150, 255, 150)
    elif highlight == 3:
        color = (150, 150, 255)
    else:
        color = (100, 200, 250)
    pygame.draw.circle(screen, color, (x, y), NODE_RADIUS)
    text = font.render(str(value), True, (0, 0, 0))
    text_rect = text.get_rect(center = (x, y))
    screen.blit(text, text_rect)

def draw_edge(screen, start_pos, end_pos):
    pygame.draw.line(screen, (0, 0, 0), start_pos, end_pos)

def draw_tree(screen, font, node, x, y, x_offset, nodes_pos = None, parent_pos = None):
    if nodes_pos is None:
        nodes_pos = {}
    if node:
        nodes_pos[node] = (x, y)
        if parent_pos:
            draw_edge(screen, parent_pos, (x, y))

        # Draw left subtree
        draw_tree(screen, font, node.left, x - x_offset, y + 80, x_offset // 2, nodes_pos, (x, y))
        # Draw right subtree
        draw_tree(screen, font, node.right, x + x_offset, y + 80, x_offset // 2, nodes_pos, (x, y))
        draw_node(screen, font, x, y, node.value)

    return nodes_pos

def draw_buttons(screen, font, input_value):
    input_box = pygame.Rect(50, 50, 180, 40)
    pygame.draw.rect(screen, (255, 255, 255), input_box)
    pygame.draw.rect(screen, (170, 170, 170), input_box, 2)
    input_text = font.render(input_value, True, (0, 0, 0))
    input_text_rect = input_text.get_rect(center=input_box.center)
    screen.blit(input_text, input_text_rect)

    buttons = {
        'Insert': pygame.Rect(250, 50, 100, 40),
        'Delete': pygame.Rect(370, 50, 100, 40),
        'In Order': pygame.Rect(200, 110, 120, 40),
        'Pre Order': pygame.Rect(350, 110, 120, 40),
        'Post Order': pygame.Rect(500, 110, 120, 40)
    }

    colors = {
        'Insert':  (21, 35, 74),
        'Delete': (21, 35, 74),
        'In Order': (255, 150, 150),
        'Pre Order': (150, 255, 150),
        'Post Order': (150, 150, 255)
    }

    for text, rect in buttons.items():
        pygame.draw.rect(screen, colors[text], rect, border_radius=6)
        pygame.draw.rect(screen, (255, 255, 255), rect, 2, border_radius=6)
        button_text = font.render(text, True, (255, 255, 255))
        button_text_rect = button_text.get_rect(center=rect.center)
        screen.blit(button_text, button_text_rect)

    traversal_text = font.render("Traversal:", True, (50, 80, 80))
    screen.blit(traversal_text, (50, 120))

    info_text = font.render("ESC: Return to menu", True, (120, 120, 120))
    screen.blit(info_text, (550, 20))

    return buttons