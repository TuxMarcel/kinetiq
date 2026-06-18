import os
os.environ["SDL_VIDEODRIVER"] = "dummy"

import pygame
import pymunk
from typing import List


class PygameCapturer:
    """Headless Pygame renderer for video capture."""
    
    WIDTH = 1080
    HEIGHT = 1920
    BG_COLOR = (15, 15, 25)
    
    def __init__(self, experiment):
        self.experiment = experiment
        pygame.init()
        self.screen = pygame.Surface((self.WIDTH, self.HEIGHT))
        self.clock = pygame.time.Clock()
    
    def render_frame(self):
        """Render one frame and return as numpy array (H, W, 3) uint8."""
        import pygame.surfarray
    
        self.screen.fill(self.BG_COLOR)
        self._draw_grid()
        for entity in self.experiment.entities:
            self._draw_entity(entity)
    
    # Convert pygame.Surface to numpy array
    # surfarray returns (W, H, 3), we need (H, W, 3)
            frame = pygame.surfarray.array3d(self.screen)
            return frame.transpose(1, 0, 2)
    
    def _draw_grid(self):
        """Draw subtle background grid."""
        grid_color = (30, 30, 45)
        spacing = 100
        for x in range(0, self.WIDTH, spacing):
            pygame.draw.line(self.screen, grid_color, (x, 0), (x, self.HEIGHT))
        for y in range(0, self.HEIGHT, spacing):
            pygame.draw.line(self.screen, grid_color, (0, y), (self.WIDTH, y))
    
    def _draw_entity(self, entity):
        """Draw a single entity."""
        # Draw trail if enabled
        if entity.trail and len(entity.trail_positions) > 1:
            trail_color = (*entity.color[:3], 100)
            trail_surface = pygame.Surface((self.WIDTH, self.HEIGHT), pygame.SRCALPHA)
            for i in range(len(entity.trail_positions) - 1):
                p1 = self._to_screen(entity.trail_positions[i])
                p2 = self._to_screen(entity.trail_positions[i + 1])
                alpha = int(255 * (i / len(entity.trail_positions)))
                pygame.draw.line(trail_surface, (*entity.color[:3], alpha), p1, p2, 3)
            self.screen.blit(trail_surface, (0, 0))
        
        # Draw shape
        shape = entity.shape
        color = entity.color
        
        if isinstance(shape, pymunk.Circle):
            pos = self._to_screen(shape.body.position)
            radius = int(shape.radius)
            pygame.draw.circle(self.screen, color, pos, radius)
            pygame.draw.circle(self.screen, (255, 255, 255), pos, radius, 2)
        
        elif isinstance(shape, pymunk.Poly):
            vertices = [self._to_screen(v.rotated(shape.body.angle) + shape.body.position) 
                       for v in shape.get_vertices()]
            pygame.draw.polygon(self.screen, color, vertices)
            pygame.draw.polygon(self.screen, (255, 255, 255), vertices, 2)
        
        elif isinstance(shape, pymunk.Segment):
            p1 = self._to_screen(shape.a + shape.body.position)
            p2 = self._to_screen(shape.b + shape.body.position)
            pygame.draw.line(self.screen, color, p1, p2, int(shape.radius * 2))
    
    def _to_screen(self, pos):
        """Convert physics coordinates to screen coordinates (flip Y)."""
        return (int(pos[0]), self.HEIGHT - int(pos[1]))