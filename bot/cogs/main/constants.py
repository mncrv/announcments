from pathlib import Path

from discord import File

ASSETS_DIR = Path(__file__).resolve().parents[2] / "assets"
DEFAULT_EVENT_IMAGE_PATH = ASSETS_DIR / "event-night.png"
DEFAULT_EVENT_IMAGE_URI = f"attachment://{DEFAULT_EVENT_IMAGE_PATH.name}"


def get_local_image_path(image_url: str) -> Path | None:
    if not image_url.startswith("attachment://"):
        return None

    path = ASSETS_DIR / image_url.removeprefix("attachment://")
    return path if path.is_file() else None


def get_local_image_file(image_url: str) -> File | None:
    path = get_local_image_path(image_url)
    return File(path) if path else None
