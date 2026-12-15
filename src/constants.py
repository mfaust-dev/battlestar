"""Shared constants for various aspects of BattleStar."""

from pathlib import Path

# Directory structure
ASSETS_DIR = Path(__file__).parents[1] / "assets"
BACKGROUNDS_DIR = ASSETS_DIR / "backgrounds"

# Display
SCREEN_WIDTH = 960
SCREEN_HEIGHT = 720
FPS = 60  # Limit refresh rate to 60 frames per second
