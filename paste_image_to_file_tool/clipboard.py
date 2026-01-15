"""Clipboard image watcher for saving pasted images."""

import hashlib
import io
import time
from pathlib import Path

from PIL import Image, ImageGrab

from paste_image_to_file_tool.logging_config import get_logger

logger = get_logger(__name__)


def get_clipboard_image() -> Image.Image | None:
    """Get image from clipboard, returns None if no image present."""
    try:
        img = ImageGrab.grabclipboard()
        if isinstance(img, Image.Image):
            return img
        return None
    except Exception as e:
        logger.debug("Failed to get clipboard image: %s", e)
        return None


def image_hash(img: Image.Image) -> str:
    """Generate hash of image for comparison."""
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    return hashlib.md5(buf.getvalue(), usedforsecurity=False).hexdigest()


def get_next_filename(directory: Path) -> tuple[int, Path]:
    """Find next available numbered filename in directory."""
    counter = 1
    while True:
        filepath = directory / f"{counter}.png"
        if not filepath.exists():
            return counter, filepath
        counter += 1


def save_image(img: Image.Image, filepath: Path) -> None:
    """Save image to file."""
    img.save(filepath, format="PNG")
    logger.debug("Saved image to %s", filepath)


def run_auto_mode(directory: Path, poll_interval: float = 0.5) -> None:
    """Auto mode: poll clipboard and save new images automatically.

    Args:
        directory: Directory to save images
        poll_interval: Seconds between clipboard checks
    """
    last_hash: str | None = None
    counter, _ = get_next_filename(directory)

    # Get initial clipboard state to avoid saving on startup
    initial_img = get_clipboard_image()
    if initial_img:
        last_hash = image_hash(initial_img)
        logger.debug("Initial clipboard has image, hash: %s", last_hash)

    print("waiting for paste (auto mode, Ctrl+C to stop)")

    try:
        while True:
            img = get_clipboard_image()
            if img:
                current_hash = image_hash(img)
                if current_hash != last_hash:
                    filepath = directory / f"{counter}.png"
                    save_image(img, filepath)
                    print(f"writing {counter}.png")
                    last_hash = current_hash
                    counter += 1
                    print("waiting for paste")

            time.sleep(poll_interval)
    except KeyboardInterrupt:
        print("\nstopped")


def run_manual_mode(directory: Path) -> None:
    """Manual mode: wait for Enter key, then grab clipboard.

    Args:
        directory: Directory to save images
    """
    counter, _ = get_next_filename(directory)

    print("waiting for paste (manual mode, press Enter to save, Ctrl+C to stop)")

    try:
        while True:
            input()  # Wait for Enter
            img = get_clipboard_image()
            if img:
                filepath = directory / f"{counter}.png"
                save_image(img, filepath)
                print(f"writing {counter}.png")
                counter += 1
            else:
                print("no image in clipboard")
            print("waiting for paste")
    except KeyboardInterrupt:
        print("\nstopped")
