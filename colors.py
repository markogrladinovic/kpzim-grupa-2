"""Palete, intenzitet pojedinih niti i raspršeni sjaj."""
import numpy as np
from PIL import Image, ImageChops, ImageFilter
from ribbon import WIDTH, HEIGHT, COUNTS

PALETTES = {
    "Nebula": ("00E5FF", "FF36D8", "7357FF"),
    "Aurora": ("00FFAA", "00D9FF", "4945FF"),
    "Solar": ("FF3158", "FFD166", "FF7648"),
    "Monochrome": ("FFFFFF", "AEB8CA", "536078"),
}
NAMES = tuple(PALETTES)
COLUMNS = np.arange(WIDTH, dtype=np.int32)


def strand_colors(name):
    """Prijelaz boje po duljini vrpce i tanke svjetlije niti uz rubove."""
    palette = np.array([list(bytes.fromhex(c)) for c in PALETTES[name]],
                       dtype=np.float32)
    result = []
    for i, count in enumerate(COUNTS):
        u = np.linspace(0, 1, count, dtype=np.float32)[:, None]
        blend = 0.44 * u + 0.23 * np.sin(COLUMNS / 330 + i) ** 2
        neighbour = palette[2 if i < 2 else 0]
        rgb = palette[i] + blend[..., None] * (neighbour - palette[i])
        level = 0.53 + 0.20 * np.cos(u * 6.28) + 0.12 * np.cos(u * 48)
        level[[0, -1]] = 1.05
        result.append(rgb * level[..., None] * (1, 0.86, 0.7)[i])
    return np.concatenate(result).astype(np.float32)


def render(y, colors):
    """Podijeli svjetlost niti na susjedne piksele i zbroji preklapanja."""
    # Izvan kadra ostavi prazno, bez iscrtavanja crte uz rub.
    visible = (y >= 0) & (y < HEIGHT - 1)
    if not visible.all():
        colors = colors * visible[..., None]
        y = np.clip(y, 0, HEIGHT - 2)

    # Dodaj međutočke samo na strmim dijelovima gdje bi nit bila isprekidana.
    delta = np.diff(y, axis=1)
    strands, col = np.where(np.abs(delta) > 1.4)
    distances = delta[strands, col]
    extra = np.floor(np.abs(distances)).astype(int)
    row = y.astype(np.int32)
    indices = ((row * WIDTH + COLUMNS) * 3).ravel()
    rgb = colors.reshape(-1, 3)
    fraction = (y - row).astype(np.float32).reshape(-1, 1)
    if extra.size:
        count = np.repeat(extra, extra)
        step = np.arange(1, count.size + 1) - np.repeat(np.cumsum(extra) - extra, extra)
        ratio = step / (count + 1)
        mid_y = np.repeat(y[strands, col], extra) + np.repeat(distances, extra) * ratio
        mid_x = np.repeat(col, extra) + (ratio > 0.5)
        mid_row = mid_y.astype(np.int32)
        indices = np.concatenate((indices, (mid_row * WIDTH + mid_x) * 3))
        fraction = np.vstack((fraction, (mid_y - mid_row).astype(np.float32)[:, None]))
        rgb = np.vstack((rgb, np.repeat(colors[strands, col], extra, axis=0)))

    # Ravan indeks omogućuje brzo zbrajanje više niti na istom pikselu.
    pixels = np.zeros(HEIGHT * WIDTH * 3, dtype=np.uint16)
    lower = (rgb * fraction).astype(np.uint16)
    upper = rgb.astype(np.uint16) - lower
    for channel in range(3):
        np.add.at(pixels, indices + channel, upper[:, channel])
        np.add.at(pixels, indices + 3 * WIDTH + channel, lower[:, channel])
    pixels = pixels.reshape(HEIGHT, WIDTH, 3)
    frame = Image.fromarray(np.minimum(pixels, 255).astype(np.uint8))

    # Sjaj računamo na manjoj slici da ostale niti zadrže oštre rubove.
    small = frame.reduce(8)
    glow = small.filter(ImageFilter.GaussianBlur(2.4))
    glow = glow.resize(frame.size, Image.Resampling.BILINEAR)
    return ImageChops.add(frame, glow, scale=1.0, offset=3)
