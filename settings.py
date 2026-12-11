"""
Program Name: Alien Invasion - Track 2
Author: Ali Tarom
Purpose: Store the settings and asset paths for the Alien Invasion game.
Starter Code Links: https://github.com/RedBeard41/alien_Invasion_starter
Date Updated: December 10, 2026
"""

from pathlib import Path


class Settings:
    """Store settings for Alien Invasion."""

    def __init__(self) -> None:
        """Initialize the game's settings."""
        self.name: str = "Alien Invasion - Track 2"
        self.screen_w = 1200
        self.screen_h = 800
        self.FPS = 60

        # Project folder
        self.base_dir = Path(__file__).resolve().parent

        # Image files
        self.bg_file = (
            self.base_dir / "Assets" / "images" / "space_background.png"
        )
        self.ship_file = (
            self.base_dir / "Assets" / "images" / "player_ship.png"
        )
        self.bullet_file = (
            self.base_dir / "Assets" / "images" / "laser_projectile.png"
        )
        self.alien_file = (
            self.base_dir / "Assets" / "images" / "enemy_ant_1.png"
        )
        self.explosion_image_file = (
            self.base_dir / "Assets" / "images" / "fireball_1.png"
        )

        # Sound files
        self.laser_sound_file = (
            self.base_dir / "Assets" / "sound" / "laser_fire.wav"
        )
        self.explosion_sound_file = (
            self.base_dir / "Assets" / "sound" / "explosion-2.wav"
        )
        self.button_sound_file = (
            self.base_dir / "Assets" / "sound" /
            "universfield-computer-mouse-click-352734.mp3"
        )
        self.game_music_file = (
            self.base_dir / "Assets" / "sound" / "The-Creeping-Blob.mp3"
        )
        self.game_over_music_file = (
            self.base_dir / "Assets" / "sound" / "Dark-Techno-City.mp3"
        )

        # Sound volumes
        self.laser_volume = 0.2
        self.explosion_volume = 0.1
        self.button_volume = 0.5
        self.game_music_volume = 0.3
        self.game_over_music_volume = 0.4

        # Score file
        self.scores_file = (
            self.base_dir / "Assets" / "file" / "scores.json"
        )

        # Font file
        self.font_file = (
            self.base_dir / "Assets" / "Fonts" /
            "Silkscreen" / "Silkscreen-Bold.ttf"
        )

        # Button settings
        self.button_w = 200
        self.button_h = 50
        self.button_color = (0, 135, 50)
        self.text_color = (255, 255, 255)
        self.button_font_size = 48

        # HUD settings
        self.HUD_font_size = 20
        self.game_over_font_size = 64
        self.game_over_text = "GAME OVER"

        # Ship settings
        self.ship_w = 40
        self.ship_h = 60
        self.ship_limit = 3

        # Alien settings
        self.alien_w = 40
        self.alien_h = 40
        self.fleet_direction = 1

        # Difficulty settings
        self.difficulty_scale = 1.1

        self.initialize_dynamic_settings()

    def initialize_dynamic_settings(self) -> None:
        """Initialize settings that change throughout the game."""
        self.ship_speed = 5

        self.bullet_speed = 7
        self.bullet_w = 32
        self.bullet_h = 32
        self.bullet_amount = 5

        self.fleet_speed = 2
        self.fleet_drop_speed = 40

        self.alien_points = 50

    def increase_difficulty(self) -> None:
        """Increase the game difficulty."""
        self.ship_speed *= self.difficulty_scale
        self.bullet_speed *= self.difficulty_scale
        self.fleet_speed *= self.difficulty_scale
