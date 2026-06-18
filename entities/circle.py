# entities/circle.py
"""Circle Entity – simplest physical object"""
import pymunk
from core.entity import BaseEntity
from core.registry import entities


@entities.register("circle")
class CircleEntity(BaseEntity):
    """Circle with radius, mass, and optional trail."""

    def __init__(self, x: float, y: float, radius: float = 20.0, **kwargs):
        self.radius = radius
        super().__init__(x, y, **kwargs)

    def _calculate_moment(self) -> float:
        return pymunk.moment_for_circle(self.mass, 0, self.radius)

    def _create_shape(self) -> pymunk.Circle:
        return pymunk.Circle(self.body, self.radius)