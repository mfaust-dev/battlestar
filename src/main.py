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
    game_title = pygame.font.Font(size=72)
    sub_title = pygame.font.Font(size=48)
    title_text = game_title.render("Battlestar", antialias=True, color="firebrick1", bgcolor=None)
    title_sub_text = sub_title.render(
        "Insert coin to continue\n"
        "   (or press spacebar)",
        antialias=True,
        color="firebrick1",
        bgcolor=None
    )

    while running:
        # Poll for events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # Game rendering
        screen.blit(background)
        screen.blit(title_text, (360, 200))
        if pygame.time.get_ticks() % 2000 < 1500:
            screen.blit(title_sub_text, (300, 600))

        # Display latest render
        pygame.display.flip()

        # Limit the framerate
        df = clock.tick(constants.FPS) / 1000

    pygame.quit()


if __name__ == "__main__":
    main()
