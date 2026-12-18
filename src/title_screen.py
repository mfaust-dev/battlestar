"""Title screen"""
from typing import override

import pygame

from constants import *
from player_ship import PlayerShip


class TitleScreen:

    def __init__(self, screen: pygame.Surface) -> None:
        self.screen = screen
        self.background = pygame.image.load(BACKGROUNDS_DIR / "stars1.png")
        self.main_title = pygame.font.Font(size=MAIN_TITLE_SIZE).render(
            "Battlestar", False, "firebrick1"
        )
        self.subtitle = pygame.font.Font(size=SUBTITLE_SIZE).render(
            f"Insert Coin to Continue\n{'(or press Spacebar)':^25}", False, "firebrick1"
        )
        self.ship = PlayerShip()

    def update(self, df: int | float) -> None:
        self.screen.blit(self.background)
        self.screen.blit(self.ship.image, self.ship.rect)

        v2 = pygame.Vector2(SCREEN_WIDTH, 0)
        self.ship.update(df, v2)

        self.screen.blit(self.main_title, (SCREEN_WIDTH / 2 - self.main_title.get_width() / 2, SCREEN_HEIGHT / 3))
        if pygame.time.get_ticks() % SUBTITLE_SPAN < SUBTITLE_ON:
            self.screen.blit(self.subtitle, (SCREEN_WIDTH / 2 - self.subtitle.get_width() / 2, SCREEN_HEIGHT * 3/4))
