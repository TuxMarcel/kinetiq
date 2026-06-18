# core/entity.py
"""
Base Entity class for all physical objects.
Entities combine a pymunk.Body (physics) with a pymunk.Shape (collision).
"""
from abc import ABC, abstractmethod
from typing import Tuple, List, Optional
import pymunk
from pymunk import space


class BaseEntity(ABC):
    """Abstract base class for all physical entities."""
    
    def __init__(
        self,
        x: float,
        y: float,
        mass: float = 1.0,
        elasticity: float = 0.5,
        friction: float = 0.5,
        color: Tuple[int, int, int, int] = (255, 255, 255, 255),
        trail: bool = False,
        trail_length: int = 10,
        material: str = "default",
    ):
        """
        Initialize entity.
        
        Args:
            x, y: Initial position
            mass: Mass in kg (0 = static)
            elasticity: Bounciness (0-1)
            friction: Surface friction (0-1)
            color: RGBA color tuple
            trail: Enable trail rendering
            trail_length: Number of trail positions to store
            material: Material type for sound synthesis
        """
        self.mass = mass
        self.elasticity = elasticity
        self.friction = friction
        self.color = color
        self.trail = trail
        self.trail_length = trail_length
        self.trail_positions: List[Tuple[float, float]] = []
        self.material = material
        
        # Create body
        if mass == 0:
            self.body = pymunk.Body(body_type=pymunk.Body.STATIC)
        else:
            moment = self._calculate_moment()
            self.body = pymunk.Body(mass, moment)
        
        self.body.position = (x, y)
        
        # Create shape (implemented by subclasses)
        self.shape = self._create_shape()
        self.shape.elasticity = elasticity
        self.shape.friction = friction
        
        # Metadata
        self.id = id(self)
        self.tag: Optional[str] = None
    
    @abstractmethod
    def _calculate_moment(self) -> float:
        """Calculate moment of inertia for this entity."""
        pass
    
    @abstractmethod
    def _create_shape(self) -> pymunk.Shape:
        """Create the collision shape for this entity."""
        pass
    
    def add_to_space(self, space: pymunk.Space):
        space.add(self.body, self.shape)

    def remove_from_space(self, space: pymunk.Space):
        space.remove(self.shape, self.body)
    
    def update_trail(self):
        """Update trail positions (call every frame if trail=True)."""
        if self.trail:
            pos = self.body.position
            self.trail_positions.append((pos.x, pos.y))
            if len(self.trail_positions) > self.trail_length:
                self.trail_positions.pop(0)
    
    def apply_impulse(self, impulse_x: float, impulse_y: float):
        """Apply an impulse to this entity."""
        self.body.apply_impulse_at_local_point((impulse_x, impulse_y))
    
    def get_velocity(self) -> Tuple[float, float]:
        """Get current velocity."""
        return tuple(self.body.velocity)
    
    def get_position(self) -> Tuple[float, float]:
        """Get current position."""
        return tuple(self.body.position)