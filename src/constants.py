"""Shared constants for various aspects of BattleStar."""

from pathlib import Path

# Directory structure
ASSETS_DIR = Path(__file__).parents[1] / "assets"
BACKGROUNDS_DIR = ASSETS_DIR / "backgrounds"
PLAYER_DIR = ASSETS_DIR / "player"

# Display
SCREEN_WIDTH = 960
SCREEN_HEIGHT = 720
FPS = 60 # Limit refresh rate to 60 frames per second

# UI
MAIN_TITLE_SIZE = 72
SUBTITLE_SIZE = 48
SUBTITLE_SPAN = 2_000 # Total flashing cycle time for subtitle
SUBTITLE_ON = 1_500 # Seconds subtitle displays while flashing

# Ship speeds
SHIP_TITLE_SPEED = 2_000 # Pixels per second
