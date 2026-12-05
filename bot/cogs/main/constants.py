from pathlib import Path

from discord import File

ASSETS_DIR = Path(__file__).resolve().parents[2] / "assets"
DEFAULT_EVENT_IMAGE_PATH = ASSETS_DIR / "event-night.png"
DEFAULT_EVENT_IMAGE_URI = f"attachment://{DEFAULT_EVENT_IMAGE_PATH.name}"


def get_default_event_image_file() -> File:
    return File(DEFAULT_EVENT_IMAGE_PATH)
