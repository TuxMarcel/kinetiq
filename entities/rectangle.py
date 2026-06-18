import pymunk
from core.entity import BaseEntity
from core.registry import entities

@entities.register("rectangle")
class RectangleEntity(BaseEntity):
    def __init__(self, x, y, width=40.0, height=60.0, angle=0.0, **kwargs):
        self.width = width
        self.height = height
        super().__init__(x, y, **kwargs)
        self.body.angle = angle
    
    def _calculate_moment(self):
        return pymunk.moment_for_box(self.mass, (self.width, self.height))
    
    def _create_shape(self):
        hw, hh = self.width / 2, self.height / 2
        vertices = [(-hw, -hh), (hw, -hh), (hw, hh), (-hw, hh)]
        return pymunk.Poly(self.body, vertices)