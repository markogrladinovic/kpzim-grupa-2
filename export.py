"""Pregled i spremanje čistog kadra bez kontrola."""
from datetime import datetime
from pathlib import Path


class Preview:
    def __init__(self):
        self.paused = False
        self.frame = None

    def toggle(self):
        self.paused = not self.paused

    def save(self, palette):
        folder = Path(__file__).resolve().parent / "izvoz"
        folder.mkdir(exist_ok=True)
        stamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
        filename = folder / f"Niti_{palette}_{stamp}.png"
        self.frame.save(filename)
        return filename
