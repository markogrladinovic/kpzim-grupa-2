"""Lokalni otklon niti i prigušeni povratak na putanju."""
import math
import numpy as np
from ribbon import X, COUNTS


class Motion:
    def __init__(self):
        self.offset = np.zeros((sum(COUNTS), len(X)), dtype=np.float32)
        self.velocity = np.zeros_like(self.offset)
        self.previous = None
        self.energy = 0.0

    def advance(self, base, pointer, dt, strength=1.0):
        dt = max(0.001, min(dt, 0.05))
        speed = 0.0
        if pointer is not None and self.previous is not None:
            speed = math.dist(pointer, self.previous) / dt
        self.previous = pointer
        self.energy = max(min(speed / 1350, 1), self.energy * math.exp(-7 * dt))

        target = np.zeros_like(base)
        if pointer is not None:
            mx, my = pointer
            radius = 116 + 52 * self.energy
            dy = base - my
            distance_sq = (X - mx) ** 2 + dy ** 2
            weight = np.maximum(0, 1 - distance_sq / radius ** 2) ** 2
            # Otklon prema gore ili dolje, bez lomljenja redoslijeda stupaca.
            target = strength * (58 + 42 * self.energy) * weight * np.tanh(dy / 14)

        # Kratki koraci održavaju povratak stabilnim i kad se prikaz uspori.
        steps = math.ceil(dt * 120)
        step = dt / steps
        for _ in range(steps):
            acceleration = 132 * (target - self.offset) - 13 * self.velocity
            self.velocity += acceleration * step
            self.offset += self.velocity * step
        return base + self.offset
