from abc import ABC, abstractmethod
from typing import Tuple, List
import pymunk


class BaseEngine(ABC):
    """Abstract base class for physics engines."""
    
    def __init__(
        self,
        gravity: Tuple[float, float] = (0, -900),
        iterations: int = 30,
        damping: float = 0.999,
    ):
        self.space = pymunk.Space()
        self.space.gravity = gravity
        self.space.iterations = iterations
        self.space.damping = damping
        
        self.time = 0.0
        self.sub_steps = 1
        
        self.collision_events: List[dict] = []
    
    @abstractmethod
    def step(self, dt: float):
        """Advance physics by dt seconds."""
        pass
    
    def add_body(self, body: pymunk.Body):
        self.space.add(body)
    
    def add_shape(self, shape: pymunk.Shape):
        self.space.add(shape)
    
    def add_constraint(self, constraint: pymunk.Constraint):
        self.space.add(constraint)
    
    def clear_collisions(self):
        self.collision_events.clear()
    
    def get_body_count(self) -> int:
        return len([b for b in self.space.bodies if b.body_type == pymunk.Body.DYNAMIC])