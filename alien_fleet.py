"""
Program Name: Alien Invasion - Track 2
Author: Ali Tarom
Purpose: Manage the alien fleet and its wedge formation.
Starter Code Links: https://github.com/RedBeard41/alien_Invasion_starter
Date Updated: November 28, 2026
"""

import pygame
from typing import TYPE_CHECKING

from alien import Alien

if TYPE_CHECKING:
    from alien_invasion import AlienInvasion


class AlienFleet:
    """Manage the fleet of aliens."""

    def __init__(self, game: "AlienInvasion") -> None:
        """Initialize the alien fleet."""
        self.game = game
        self.settings = game.settings

        self.fleet = pygame.sprite.Group()
        self.fleet_direction = self.settings.fleet_direction
        self.fleet_drop_speed = self.settings.fleet_drop_speed

        self.create_fleet()

    def create_fleet(self) -> None:
        """Create aliens in a downward-pointing wedge formation."""
        alien_w = self.settings.alien_w
        alien_h = self.settings.alien_h

        spacing_x = alien_w + 30
        spacing_y = alien_h + 25

        center_x = self.settings.screen_w // 2
        start_y = 70

        row_counts = [1, 3, 5, 7, 9]

        for row, alien_count in enumerate(row_counts):
            current_y = start_y + row * spacing_y

            row_width = (alien_count - 1) * spacing_x
            start_x = center_x - row_width // 2

            for col in range(alien_count):
                current_x = start_x + col * spacing_x
                self._create_alien(current_x, current_y)

    def _create_alien(
        self, current_x: int, current_y: int
    ) -> None:
        """Create an alien and add it to the fleet."""
        new_alien = Alien(self.game, current_x, current_y)
        self.fleet.add(new_alien)

    def update(self) -> None:
        """Update the alien fleet."""
        self.check_fleet_edges()
        self.fleet.update()

    def check_fleet_edges(self) -> None:
        """Change fleet direction and move it down at screen edges."""
        for alien in self.fleet:
            if alien.check_edges():
                self.fleet_direction *= -1
                self.settings.fleet_direction = self.fleet_direction
                self.drop_fleet()
                break

    def check_fleet_bottom(self) -> bool:
        """Check whether any alien has reached the bottom."""
        for alien in self.fleet:
            if alien.rect.bottom >= self.game.screen.get_rect().bottom:
                return True

        return False

    def check_collisions(self, other_group):
        """Check for collisions between bullets and aliens."""
        return pygame.sprite.groupcollide(
            self.fleet,
            other_group,
            True,
            True
        )

    def drop_fleet(self) -> None:
        """Move the entire fleet down."""
        for alien in self.fleet:
            alien.y += self.fleet_drop_speed

    def draw(self) -> None:
        """Draw the alien fleet."""
        self.fleet.draw(self.game.screen)
