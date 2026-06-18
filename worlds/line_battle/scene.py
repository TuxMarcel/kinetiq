import random
import math
import pymunk
from core.experiment import BaseExperiment
from core.registry import worlds
from engines.pymunk_engine import PymunkEngine
from entities.circle import CircleEntity


@worlds.register("line_battle")
class LineBattleWorld(BaseExperiment):
    name = "line_battle"
    description = "Last Man Standing – Bälle sammeln Linien"
    
    MIN_SPEED = 150
    MAX_SPEED = 600
    SUDDEN_DEATH_TIME = 90
    SUDDEN_DEATH_MULTIPLIER = 1.5
    
    def setup(self):
        rng = random.Random(self.seed)
        
        self.num_balls = rng.randint(2, 3)
        self.arena_radius = rng.randint(400, 600)
        self.ball_radius = rng.randint(30, 50)
        self.start_lines = rng.randint(3, 5)
        
        self.engine = PymunkEngine(gravity=(0, 0))
        
        self._create_arena_walls()
        
        self.balls = []
        for i in range(self.num_balls):
            ball = self._create_ball(rng, i)
            self.balls.append(ball)
            self.add_entity(ball)
        
        self.match_finished = False
        self.winner = None
        self.sudden_death_active = False
        self.sudden_death_count = 0
    
    def _create_arena_walls(self):
        segments = 36
        center_x, center_y = 540, 960
        
        for i in range(segments):
            angle1 = 2 * math.pi * i / segments
            angle2 = 2 * math.pi * (i + 1) / segments
            
            x1 = center_x + self.arena_radius * math.cos(angle1)
            y1 = center_y + self.arena_radius * math.sin(angle1)
            x2 = center_x + self.arena_radius * math.cos(angle2)
            y2 = center_y + self.arena_radius * math.sin(angle2)
            
            from entities.segment import SegmentEntity
            wall = SegmentEntity(x1, y1, x2, y2, thickness=5,
                                color=(100, 100, 150, 255), material="stone")
            self.add_entity(wall)
    
    def _create_ball(self, rng, index):
        angle = 2 * math.pi * index / self.num_balls
        distance = self.arena_radius * 0.4
        
        center_x, center_y = 540, 960
        x = center_x + distance * math.cos(angle)
        y = center_y + distance * math.sin(angle)
        
        speed = rng.uniform(self.MIN_SPEED, self.MAX_SPEED * 0.5)
        direction = rng.uniform(0, 2 * math.pi)
        
        ball = CircleEntity(
            x, y,
            radius=self.ball_radius,
            mass=1.0,
            color=self._get_ball_color(index),
            trail=True,
            trail_length=20,
            material="rubber"
        )
        
        vx = speed * math.cos(direction)
        vy = speed * math.sin(direction)
        ball.body.velocity = (vx, vy)
        
        ball.lines = self.start_lines
        ball.eliminated = False
        ball.index = index
        
        return ball
    
    def _get_ball_color(self, index):
        colors = [
            (255, 100, 100, 255),
            (100, 255, 100, 255),
            (100, 100, 255, 255),
        ]
        return colors[index % len(colors)]
    
    def post_step(self, dt):
        for ball in self.balls:
            if not ball.eliminated:
                self._clamp_speed(ball)
        
        self._check_ball_collisions()
        
        if self.time >= self.SUDDEN_DEATH_TIME and not self.sudden_death_active:
            self._activate_sudden_death()
        
        alive_balls = [b for b in self.balls if not b.eliminated]
        if len(alive_balls) <= 1:
            self.match_finished = True
            self.winner = alive_balls[0] if alive_balls else None
    
    def _check_ball_collisions(self):
        for i, ball_a in enumerate(self.balls):
            if ball_a.eliminated:
                continue
            
            for ball_b in self.balls[i+1:]:
                if ball_b.eliminated:
                    continue
                
                pos_a = ball_a.body.position
                pos_b = ball_b.body.position
                dx = pos_a.x - pos_b.x
                dy = pos_a.y - pos_b.y
                dist = math.sqrt(dx * dx + dy * dy)
                
                min_dist = ball_a.shape.radius + ball_b.shape.radius
                if dist <= min_dist:
                    vel_a = ball_a.body.velocity
                    vel_b = ball_b.body.velocity
                    dvx = vel_a.x - vel_b.x
                    dvy = vel_a.y - vel_b.y
                    rel_speed = math.sqrt(dvx * dvx + dvy * dvy)
                    
                    if rel_speed > 200:
                        ball_a.lines -= 1
                        ball_b.lines -= 1
                        
                        if ball_a.lines <= 0:
                            ball_a.eliminated = True
                        if ball_b.lines <= 0:
                            ball_b.eliminated = True
    
    def _clamp_speed(self, ball):
        vx, vy = ball.body.velocity
        speed = math.sqrt(vx * vx + vy * vy)
        
        if speed < self.MIN_SPEED:
            if speed > 0:
                factor = self.MIN_SPEED / speed
                ball.body.velocity = (vx * factor, vy * factor)
            else:
                angle = random.uniform(0, 2 * math.pi)
                ball.body.velocity = (
                    self.MIN_SPEED * math.cos(angle),
                    self.MIN_SPEED * math.sin(angle)
                )
        
        elif speed > self.MAX_SPEED:
            factor = self.MAX_SPEED / speed
            ball.body.velocity = (vx * factor, vy * factor)
    
    def _activate_sudden_death(self):
        self.sudden_death_active = True
        self.sudden_death_count += 1
        
        print(f"⚠️  SUDDEN DEATH #{self.sudden_death_count} activated!")
        
        for ball in self.balls:
            if not ball.eliminated:
                vx, vy = ball.body.velocity
                ball.body.velocity = (
                    vx * self.SUDDEN_DEATH_MULTIPLIER,
                    vy * self.SUDDEN_DEATH_MULTIPLIER
                )
    
    def is_match_finished(self):
        return self.match_finished