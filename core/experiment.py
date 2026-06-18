# core/experiment.py
"""
Base Experiment class for world definitions.
Experiments compose engines, entities, and scene logic.
"""
from abc import ABC, abstractmethod
from typing import List, Dict, Any, Optional
import random
from core.engine import BaseEngine
from core.entity import BaseEntity


class BaseExperiment(ABC):
    """Abstract base class for all experiments/worlds."""
    
    name: str = "unnamed"
    description: str = ""
    config_file: Optional[str] = None  # Path to YAML config
    
    def __init__(self, seed: int = 0):
        """
        Initialize experiment.
        
        Args:
            seed: Random seed for deterministic behavior (0 = random)
        """
        self.seed = seed if seed != 0 else random.randint(1, 999999)
        self.rng = random.Random(self.seed)
        
        self.engine: Optional[BaseEngine] = None
        self.entities: List[BaseEntity] = []
        self.constraints: List[Any] = []
        
        self.time = 0.0
        self.duration = 10.0  # Default duration in seconds
        
        self.config: Dict[str, Any] = {}
    
    @abstractmethod
    def setup(self):
        """
        Setup the experiment: create engine, entities, constraints.
        Must be implemented by subclasses.
        """
        pass
    
    def pre_step(self, dt: float):
        """Hook called before physics step. Override if needed."""
        pass
    
    def post_step(self, dt: float):
        """Hook called after physics step. Override if needed."""
        self.time += dt
        
        # Update trails
        for entity in self.entities:
            entity.update_trail()
    
    def get_visual_data(self) -> Dict[str, Any]:
        """
        Return visual data for renderer (background, camera, etc.).
        Override in subclasses.
        """
        return {
            "background": {
                "grid": False,
                "stars": False,
            },
            "camera": {
                "mode": "flat",  # flat, isometric, follow
                "anchor": None,
            }
        }
    
    def get_duration(self) -> float:
        """Return experiment duration in seconds."""
        return self.duration
    
    def add_entity(self, entity: BaseEntity):
        """Add an entity to the experiment."""
        self.entities.append(entity)
        if self.engine:
            entity.add_to_space(self.engine.space)
    
    def remove_entity(self, entity: BaseEntity):
        """Remove an entity from the experiment."""
        if entity in self.entities:
            self.entities.remove(entity)
            if self.engine:
                entity.remove_from_space(self.engine.space)
    
    def cleanup(self):
        """Cleanup resources. Override if needed."""
        self.entities.clear()
        self.constraints.clear()