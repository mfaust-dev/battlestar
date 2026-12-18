"""Entry point for BattleStar, a scrolling space shooter."""

import random

import pygame

from constants import *
from title_screen import TitleScreen


def main() -> None:
    """Initialize pygame and run the main game loop."""
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    title = TitleScreen(screen)

    df = 0
    running = True
    while running:
        # Poll for events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # Game rendering
        title.update(df)

        # Display latest render
        pygame.display.flip()

        # Limit the framerate
        df = clock.tick(FPS) / 1000

    pygame.quit()


if __name__ == "__main__":
    main()
