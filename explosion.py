"""
Program Name: Alien Invasion - Track 2
Author: Ali Tarom
Purpose: Display an explosion when an alien is destroyed.
Starter Code Links: https://github.com/RedBeard41/alien_Invasion_starter
Date Updated: November 28, 2026
"""

import pygame


class Explosion(pygame.sprite.Sprite):
    """Display a short explosion effect."""

    def __init__(
        self, game, center: tuple[int, int]
    ) -> None:
        """Load the explosion image and set its position."""
        super().__init__()

        self.image = pygame.image.load(
            str(game.settings.explosion_image_file)
        ).convert_alpha()

        self.image = pygame.transform.scale(
            self.image, (48, 48)
        )

        self.rect = self.image.get_rect(center=center)
        self.start_time = pygame.time.get_ticks()
        self.duration = 250

    def update(self) -> None:
        """Remove the explosion after its display time."""
        elapsed = pygame.time.get_ticks() - self.start_time

        if elapsed >= self.duration:
            self.kill()
