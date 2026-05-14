import pygame

WIDTH, HEIGHT = 800, 600
FOOTER_HEIGHT = 40
SCREEN_HEIGHT = HEIGHT + FOOTER_HEIGHT

def draw_footer(screen, page_name):
    pygame.draw.rect(screen, (255, 255, 255), (0, HEIGHT, WIDTH, FOOTER_HEIGHT))
    footer_font = pygame.font.SysFont(None, 20)
    text = footer_font.render(f"Current Page: {page_name}", True, (0, 0, 0))
    screen.blit(text, (20, HEIGHT + 15))