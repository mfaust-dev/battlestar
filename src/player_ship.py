"""Player ship module."""

from typing import override

import pygame

from constants import *


class PlayerShip(pygame.sprite.Sprite):

    def __init__(self, location: tuple[int, int] = (0, 0)) -> None:
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load(PLAYER_DIR / "ship.png")
        self.rect = self.image.get_frect(topleft=location)

    @override
    def update(self, df: float | int, destination: pygame.Vector2) -> None:
        position = pygame.Vector2(self.rect.topleft)
        self.rect.topleft = position.move_towards(
            destination,
            SHIP_TITLE_SPEED * df
        )
