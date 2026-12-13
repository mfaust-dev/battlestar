"""Entry point for BattleStar, a scrolling space shooter."""

import pygame

import constants


def main() -> None:
    """Initialize pygame and run the main game loop."""
    pygame.init()
    screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    running = True

    while running:
        # Poll for events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # Game rendering
        screen.fill("black")

        # Display latest render
        pygame.display.flip()

        # Limit the framerate
        clock.tick(constants.FPS)

    pygame.quit()
    print(constants.ASSET_DIR)


if __name__ == "__main__":
    main()
