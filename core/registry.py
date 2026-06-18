# core/registry.py
"""
Dynamic Registry System for Engines, Entities, and Worlds.
Uses decorator-based registration for clean, modular code.
"""
from typing import Type, Dict, TypeVar, Optional, Any

T = TypeVar("T")


class Registry:
    """Generic registry for dynamic component discovery."""
    
    def __init__(self, name: str):
        self.name = name
        self._items: Dict[str, Type[T]] = {}
    
    def register(self, key: str):
        """Decorator to register a class."""
        def decorator(cls: Type[T]) -> Type[T]:
            if key in self._items:
                raise ValueError(f"{self.name} '{key}' already registered")
            self._items[key] = cls
            return cls
        return decorator
    
    def get(self, key: str) -> Type[T]:
        """Retrieve a registered class by key."""
        if key not in self._items:
            available = ", ".join(sorted(self._items.keys()))
            raise KeyError(f"{self.name} '{key}' not found. Available: {available}")
        return self._items[key]
    
    def list_all(self) -> Dict[str, Type[T]]:
        """Return all registered items."""
        return dict(self._items)
    
    def exists(self, key: str) -> bool:
        """Check if a key is registered."""
        return key in self._items


# Global registries
engines = Registry("Engine")
entities = Registry("Entity")
worlds = Registry("World")


def get_world(name: str) -> Type:
    """Convenience function to get a world by name."""
    return worlds.get(name)


def list_worlds() -> Dict[str, Type]:
    """Convenience function to list all worlds."""
    return worlds.list_all()