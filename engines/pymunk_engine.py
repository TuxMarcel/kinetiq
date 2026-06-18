import pymunk
from core.engine import BaseEngine
from core.registry import engines


@engines.register("pymunk")
class PymunkEngine(BaseEngine):
    """Standard 2D physics engine wrapping pymunk.Space."""

    def __init__(self, gravity=(0, -900), iterations=30, damping=0.999):
        super().__init__(gravity=gravity, iterations=iterations, damping=damping)

    def step(self, dt: float):
        sub_dt = dt / self.sub_steps
        for _ in range(self.sub_steps):
            self.space.step(sub_dt)
            self.time += sub_dt