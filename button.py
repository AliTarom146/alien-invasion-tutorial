"""
Program Name: Alien Invasion - Track 2
Author: Ali Tarom
Purpose: Create and manage the Play button, including its appearance and click detection.
Starter Code Links: https://github.com/RedBeard41/alien_Invasion_starter
Date Updated: December, 2026
"""

import pygame.font
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion


class Button:
    """Create a button for the game."""

    def __init__(self, game: 'AlienInvasion', msg: str):
        """Initialize button attributes."""
        self.game = game
        self.screen = game.screen
        self.boundaries = game.screen.get_rect()
        self.settings = game.settings
        self.font = pygame.font.Font(
            self.settings.font_file,
            self.settings.button_font_size
        )
        self.rect = pygame.Rect(
            0, 0, self.settings.button_w, self.settings.button_h
        )
        self.rect.center = self.boundaries.center
        self._prep_msg(msg)

    def _prep_msg(self, msg: str) -> None:
        """Prepare the button message."""
        self.msg_image = self.font.render(
            msg, True, self.settings.text_color, None
        )
        self.msg_image_rect = self.msg_image.get_rect()
        self.msg_image_rect.center = self.rect.center

    def draw(self) -> None:
        """Draw the button."""
        self.screen.fill(self.settings.button_color, self.rect)
        self.screen.blit(self.msg_image, self.msg_image_rect)

    def check_clicked(self, mouse_pos) -> bool:
        """Check whether the button was clicked."""
        return self.rect.collidepoint(mouse_pos)
