"""Niti | Pokreni u Thonnyju u načinu Imported mode for py5."""
from random import uniform
from time import perf_counter

import numpy as np
from colors import NAMES, PALETTES, render, strand_colors
from export import Preview
from motion import Motion
from ribbon import WIDTH, HEIGHT, COUNTS, paths, smooth

preview = Preview()
movement = Motion()
phases = [0.0] * len(COUNTS)
palette_name = NAMES[0]
thread_rgb = strand_colors(palette_name)
elapsed = 0.0
previous_time = 0.0
pointer = None
positions = None
panel_open = False
dragging = None
flow_speed = 1.0
strength = 1.0
notice = ""
notice_until = 0.0
PANEL_X = WIDTH - 294
TRACK_X = PANEL_X + 22
TRACK_WIDTH = 222


def settings():
    size(WIDTH, HEIGHT)
    pixel_density(1)


def setup():
    global previous_time
    frame_rate(60)
    window_title("Niti   /   H za kontrole")
    previous_time = perf_counter()


def draw():
    global elapsed, previous_time, positions
    now = perf_counter()
    dt = min(now - previous_time, 0.05)
    previous_time = now
    if not preview.paused or positions is None:
        elapsed += dt * flow_speed
        base = np.vstack([paths(i, elapsed, phase) for i, phase in enumerate(phases)])
        shifted = movement.advance(base, pointer, dt, strength)
        positions = smooth(shifted)
        preview.frame = render(positions, thread_rgb)

    set_np_pixels(np.asarray(preview.frame), bands="RGB")
    if panel_open:
        draw_panel()
    if now < notice_until:
        no_stroke()
        fill(10, 14, 27, 235)
        rect(24, HEIGHT - 66, 330, 42, 10)
        fill(240)
        text_size(14)
        text(notice, 40, HEIGHT - 40)


def draw_panel():
    no_stroke()
    fill(13, 17, 31, 241)
    rect(PANEL_X, 26, 266, 324, 16)
    fill(245)
    text_size(19)
    text("Niti", TRACK_X, 60)
    text_size(13)
    text(palette_name, TRACK_X + 126, 59)
    for i, name in enumerate(NAMES):
        left = TRACK_X + i * 58
        for j, swatch in enumerate(PALETTES[name]):
            fill(*bytes.fromhex(swatch))
            rect(left + 16 * j, 80, 16, 22)
        if name == palette_name:
            fill(240)
            rect(left, 107, 48, 2)

    for label, value, top in (("Brzina vrpci", flow_speed, 161),
                              ("Jačina odmaka", strength, 218)):
        fill(230)
        text(label, TRACK_X, top - 15)
        text(f"{value:.1f}×", TRACK_X + 187, top - 15)
        fill(64, 71, 94)
        rect(TRACK_X, top, TRACK_WIDTH, 3)
        fill(154, 222, 255)
        length = value / 2 * TRACK_WIDTH
        rect(TRACK_X, top, length, 3)
        circle(TRACK_X + length, top + 1, 12)

    fill(198, 208, 227)
    text("Razmaknica   " + ("Nastavi" if preview.paused else "Pauza"), TRACK_X, 263)
    text("R   Nova kompozicija", TRACK_X, 286)
    text("S   Spremi PNG       H   Sakrij", TRACK_X, 309)
    text("1–4   Odaberi paletu", TRACK_X, 332)


def select_palette(index):
    global palette_name, thread_rgb
    palette_name = NAMES[index]
    thread_rgb = strand_colors(palette_name)
    if positions is not None:
        preview.frame = render(positions, thread_rgb)


def key_pressed():
    global panel_open, dragging, movement, phases, positions, notice, notice_until
    pressed = str(key).lower()
    if pressed in ("1", "2", "3", "4"):
        select_palette(int(pressed) - 1)
    elif pressed == " ":
        preview.toggle()
        movement.previous = None
    elif pressed == "h":
        panel_open = not panel_open
        dragging = None
        mouse_moved()
    elif pressed == "r":
        phases = [uniform(-3.14, 3.14) for _ in COUNTS]
        movement = Motion()
        positions = None
    elif pressed == "s" and preview.frame is not None:
        try:
            filename = preview.save(palette_name)
            print("Spremljeno:", filename)
            notice = "PNG je spremljen u mapu izvoz."
        except OSError as error:
            print(error)
            notice = "Spremanje nije uspjelo. Provjeri mapu."
        notice_until = perf_counter() + 2


def mouse_moved():
    global pointer
    over_panel = panel_open and PANEL_X <= mouse_x <= PANEL_X + 266 and 26 <= mouse_y <= 350
    pointer = None if over_panel or dragging else (mouse_x, mouse_y)


def mouse_exited():
    global pointer, dragging
    pointer = None
    dragging = None


def mouse_pressed():
    global dragging
    mouse_moved()
    if not panel_open or not TRACK_X - 6 <= mouse_x <= TRACK_X + TRACK_WIDTH + 6:
        return
    if 78 <= mouse_y <= 107:
        select_palette(min(3, max(0, (mouse_x - TRACK_X) // 58)))
    elif abs(mouse_y - 161) <= 12:
        dragging = "speed"
    elif abs(mouse_y - 218) <= 12:
        dragging = "strength"
    if dragging:
        mouse_dragged()


def mouse_dragged():
    global flow_speed, strength
    mouse_moved()
    value = min(2, max(0, 2 * (mouse_x - TRACK_X) / TRACK_WIDTH))
    if dragging == "speed":
        flow_speed = value
    elif dragging == "strength":
        strength = value


def mouse_released():
    global dragging
    dragging = None
    mouse_moved()
