import math
import pymunk
from core.entity import BaseEntity
from core.registry import entities


@entities.register("polygon")
class PolygonEntity(BaseEntity):
    def __init__(self, x, y, sides=6, radius=25.0, angle=0.0, **kwargs):
        if sides < 3:
            raise ValueError("Polygon needs at least 3 sides")
        self.sides = sides
        self.radius = radius
        super().__init__(x, y, **kwargs)
        self.body.angle = angle

    def _calculate_moment(self):
        return pymunk.moment_for_circle(self.mass, 0, self.radius)

    def _create_shape(self):
        vertices = []
        for i in range(self.sides):
            a = 2 * math.pi * i / self.sides
            vertices.append((self.radius * math.cos(a), self.radius * math.sin(a)))
        return pymunk.Poly(self.body, vertices)