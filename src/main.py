"""Entry point for BattleStar, a scrolling space shooter."""

import pygame

import constants


def main() -> None:
    """Initialize pygame and run the main game loop."""
    pygame.init()
    screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    running = True
    background = pygame.image.load(constants.BACKGROUNDS_DIR / "stars1.png")

    while running:
        # Poll for events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # Game rendering
        screen.blit(background)

        # Display latest render
        pygame.display.flip()

        # Limit the framerate
        clock.tick(constants.FPS)

    pygame.quit()


if __name__ == "__main__":
    main()
