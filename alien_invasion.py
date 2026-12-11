"""
Program Name: Alien Invasion - Track 2
Author: Ali Tarom
Purpose: Run the custom space shooter with a start screen, HUD,
         scoring, lives, levels, sound effects, and background music.
Starter Code Links: https://github.com/RedBeard41/alien_Invasion_starter
Date Updated: December 10, 2026
"""

import sys
import pygame

from settings import Settings
from ship import Ship
from arsenal import Arsenal
from alien_fleet import AlienFleet
from explosion import Explosion
from game_stats import GameStats
from button import Button
from hud import HUD


class AlienInvasion:
    """Manage the game and its main components."""

    def __init__(self) -> None:
        """Initialize the game and create its resources."""
        pygame.init()
        pygame.mixer.init()

        self.settings = Settings()

        self.screen = pygame.display.set_mode(
            (self.settings.screen_w, self.settings.screen_h)
        )
        pygame.display.set_caption(self.settings.name)

        self.background = pygame.image.load(
            str(self.settings.bg_file)
        ).convert()
        self.background = pygame.transform.scale(
            self.background,
            (self.settings.screen_w, self.settings.screen_h)
        )

        # Load sound effects.
        self.laser_sound = pygame.mixer.Sound(
            str(self.settings.laser_sound_file)
        )
        self.laser_sound.set_volume(self.settings.laser_volume)

        self.explosion_sound = pygame.mixer.Sound(
            str(self.settings.explosion_sound_file)
        )
        self.explosion_sound.set_volume(
            self.settings.explosion_volume
        )

        self.button_sound = pygame.mixer.Sound(
            str(self.settings.button_sound_file)
        )
        self.button_sound.set_volume(
            self.settings.button_volume
        )

        # Prepare the game-over message.
        self.game_over_font = pygame.font.Font(
            str(self.settings.font_file),
            self.settings.game_over_font_size
        )
        self.game_over_image = self.game_over_font.render(
            self.settings.game_over_text,
            True,
            (255, 40, 40)
        )
        self.game_over_rect = self.game_over_image.get_rect()
        self.game_over_rect.centerx = (
            self.settings.screen_w // 2
        )
        self.game_over_rect.centery = (
            self.settings.screen_h // 2 - 100
        )

        # Load game statistics and display components.
        self.stats = GameStats(self)
        self.hud = HUD(self)
        self.play_button = Button(self, "PLAY")

        # Create game objects.
        self.arsenal = Arsenal(self)
        self.ship = Ship(self, self.arsenal)
        self.alien_fleet = AlienFleet(self)
        self.explosions = pygame.sprite.Group()

        # Start on the title screen.
        self.game_active = False

    def run_game(self) -> None:
        """Run the main game loop."""
        clock = pygame.time.Clock()

        while True:
            clock.tick(self.settings.FPS)
            self._check_events()

            if self.game_active:
                self.ship.update()
                self.alien_fleet.update()
                self._check_bullet_alien_collisions()

                if self.game_active:
                    self._check_ship_alien_collisions()

                if self.game_active and self.alien_fleet.check_fleet_bottom():
                    self._ship_hit()

            self.explosions.update()
            self._update_screen()

    def _check_events(self) -> None:
        """Respond to keyboard, mouse, and window events."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            elif event.type == pygame.KEYDOWN:
                self._check_keydown_events(event)

            elif event.type == pygame.KEYUP:
                self._check_keyup_events(event)

            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    mouse_pos = pygame.mouse.get_pos()

                    if self.play_button.check_clicked(mouse_pos):
                        if not self.game_active:
                            self._start_game()

    def _check_keydown_events(self, event) -> None:
        """Respond to key presses."""
        if event.key == pygame.K_RIGHT and self.game_active:
            self.ship.moving_right = True

        elif event.key == pygame.K_LEFT and self.game_active:
            self.ship.moving_left = True

        elif event.key == pygame.K_SPACE:
            if self.game_active and self.ship.fire():
                self.laser_sound.play()

        elif event.key == pygame.K_q:
            pygame.quit()
            sys.exit()

    def _check_keyup_events(self, event) -> None:
        """Respond to key releases."""
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = False

        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = False

    def _start_game(self) -> None:
        """Start or restart the game."""
        self.button_sound.play()

        pygame.mixer.music.stop()

        self.stats = GameStats(self)
        self.hud = HUD(self)

        self.arsenal.arsenal.empty()
        self.ship.center_ship()

        self.alien_fleet = AlienFleet(self)
        self.explosions.empty()

        self.ship.moving_left = False
        self.ship.moving_right = False

        self.game_active = True
        self._start_game_music()

    def _start_game_music(self) -> None:
        """Start looping background music during gameplay."""
        pygame.mixer.music.load(
            str(self.settings.game_music_file)
        )
        pygame.mixer.music.set_volume(
            self.settings.game_music_volume
        )
        pygame.mixer.music.play(-1)

    def _start_game_over_music(self) -> None:
        """Play the game-over music."""
        pygame.mixer.music.stop()
        pygame.mixer.music.load(
            str(self.settings.game_over_music_file)
        )
        pygame.mixer.music.set_volume(
            self.settings.game_over_music_volume
        )
        pygame.mixer.music.play(-1)

    def _end_game(self) -> None:
        """End the current game and start game-over music."""
        self.game_active = False

        self.ship.moving_left = False
        self.ship.moving_right = False
        self.arsenal.arsenal.empty()

        self._start_game_over_music()

    def _ship_hit(self) -> None:
        """Remove one life and reset the game objects after a hit."""
        if self.stats.ships_left > 1:
            self.stats.ships_left -= 1

            self.arsenal.arsenal.empty()
            self.alien_fleet = AlienFleet(self)
            self.ship.center_ship()

            self.ship.moving_left = False
            self.ship.moving_right = False

        else:
            self.stats.ships_left = 0
            self._end_game()

    def _check_ship_alien_collisions(self) -> None:
        """Check whether an alien collides with the player's ship."""
        if self.ship.check_collisions(self.alien_fleet.fleet):
            self._ship_hit()

    def _check_bullet_alien_collisions(self) -> None:
        """Check for bullet collisions with aliens."""
        collisions = self.alien_fleet.check_collisions(
            self.arsenal.arsenal
        )

        if collisions:
            self.stats.update(collisions)
            self.hud.update()

            for alien in collisions.keys():
                explosion = Explosion(self, alien.rect.center)
                self.explosions.add(explosion)
                self.explosion_sound.play()

        if not self.alien_fleet.fleet:
            self.stats.update_level()
            self.settings.increase_difficulty()
            self.alien_fleet = AlienFleet(self)
            self.hud.update()

    def _update_screen(self) -> None:
        """Draw the game screen and its interface."""
        self.screen.blit(self.background, (0, 0))

        if self.game_active:
            self.alien_fleet.draw()
            self.explosions.draw(self.screen)
            self.ship.draw()
            self.hud.draw()
        else:
            if self.stats.ships_left == 0:
                self.screen.blit(
                    self.game_over_image,
                    self.game_over_rect
                )

            self.play_button.draw()

        pygame.display.flip()


if __name__ == '__main__':
    ai = AlienInvasion()
    ai.run_game()