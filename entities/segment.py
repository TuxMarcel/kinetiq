import pymunk
from core.entity import BaseEntity
from core.registry import entities


@entities.register("segment")
class SegmentEntity(BaseEntity):
    def __init__(self, x1, y1, x2, y2, thickness=2.0, **kwargs):
        self.x1, self.y1 = x1, y1
        self.x2, self.y2 = x2, y2
        self.thickness = thickness
        kwargs["mass"] = 0
        super().__init__((x1 + x2) / 2, (y1 + y2) / 2, **kwargs)

    def _calculate_moment(self):
        return 0.0

    def _create_shape(self):
        return pymunk.Segment(
            self.body, (self.x1, self.y1), (self.x2, self.y2), self.thickness
        )