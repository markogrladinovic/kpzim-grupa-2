"""Putanje triju vrpci. Sve su koordinate u pikselima pregleda."""
import numpy as np

WIDTH, HEIGHT = 1280, 720
STEP = 16
X = np.arange(0, WIDTH + 1, STEP, dtype=np.float32)
COUNTS = (40, 30, 20)
HALF_WIDTHS = (114, 91, 75)
FRACTIONS = np.arange(STEP, dtype=np.float32) / STEP


def paths(index, seconds, phase):
    """Svaka nit ima svoj položaj na vrpci, od -1 do 1."""
    u = X / WIDTH
    across = np.linspace(-1, 1, COUNTS[index], dtype=np.float32)[:, None]
    angle = seconds * (0.32, -0.26, 0.21)[index] + phase
    wave = u * (6.6, 5.3, 8.4)[index] + (0.28, 2.95, 4.65)[index] + angle
    centre = HEIGHT / 2 + (132, 150, 100)[index] * np.sin(wave)
    centre += 52 * np.sin(1.64 * wave + 1.2 * index - angle * 0.65)
    centre += 24 * np.cos(3.8 * u + 0.56 * seconds + index)

    # Promjenom predznaka širine niti prelaze jedna preko druge.
    twist = (5.5 + 0.75 * index) * u + 1.7 * index - angle * 0.8
    spread = HALF_WIDTHS[index] * np.cos(twist)
    fold = 26 * np.sin(twist + 0.6) * (1 - across ** 2)
    return centre + across * spread + fold


def smooth(points):
    """Catmull-Rom interpolacija između susjednih kontrolnih točaka."""
    padded = np.pad(points, ((0, 0), (1, 1)), mode="edge")
    a, b = padded[:, :-3], padded[:, 1:-2]
    c, d = padded[:, 2:-1], padded[:, 3:]
    # Vrijednost i nagib na početku i na kraju svakog segmenta.
    start = (c - a) * 0.5
    end = (d - b) * 0.5
    quadratic = 3 * (c - b) - 2 * start - end
    cubic = 2 * (b - c) + start + end
    t = FRACTIONS
    y = (cubic[..., None] * t + quadratic[..., None]) * t + start[..., None]
    return (y * t + b[..., None]).reshape(len(points), WIDTH)
