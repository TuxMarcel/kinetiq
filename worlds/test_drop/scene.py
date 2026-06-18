from core.experiment import BaseExperiment
from core.registry import worlds
from engines.pymunk_engine import PymunkEngine
from entities.circle import CircleEntity
from entities.segment import SegmentEntity


@worlds.register("test_drop")
class TestDropWorld(BaseExperiment):
    name = "test_drop"
    description = "Simple drop test"
    
    def setup(self):
        self.engine = PymunkEngine(gravity=(0, -900))
        
        # Add a circle
        ball = CircleEntity(540, 1500, radius=40, mass=2.0, 
                           color=(255, 100, 100, 255), trail=True, material="rubber")
        self.add_entity(ball)
        
        # Add ground
        ground = SegmentEntity(0, 100, 1080, 100, thickness=5, 
                              color=(100, 100, 255, 255), material="wood")
        self.add_entity(ground)