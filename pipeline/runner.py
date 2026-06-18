from renderer.pygame_capturer import PygameCapturer
from pipeline.video_encoder import VideoEncoder


class SimulationRunner:
    def __init__(self, experiment, fps: int, duration: float, seed: int, quality_preset: str = "balanced"):
        self.experiment = experiment
        self.fps = fps
        self.duration = duration
        self.seed = seed
        self.quality_preset = quality_preset
        self.total_frames = int(duration * fps)
        self.dt = 1.0 / fps
        self._setup_quality_settings()

    def _setup_quality_settings(self):
        presets = {
            "low": {"renderer_width": 720, "renderer_height": 1280},
            "balanced": {"renderer_width": 1080, "renderer_height": 1920},
            "high": {"renderer_width": 1080, "renderer_height": 1920},
            "ultra": {"renderer_width": 1440, "renderer_height": 2560},
        }
        self.settings = presets.get(self.quality_preset, presets["balanced"])

    def run(self, output_path: str):
        self.experiment.setup()
        renderer = PygameCapturer(self.experiment)
        encoder = VideoEncoder(
            self.settings["renderer_width"],
            self.settings["renderer_height"],
            self.fps,
            output_path
        )
        encoder.setup()

        print(f"\nRendering '{self.experiment.name}'")
        print(f"  Resolution: {self.settings['renderer_width']}x{self.settings['renderer_height']}")
        print(f"  FPS: {self.fps} | Max Duration: {self.duration}s | Seed: {self.seed}")
        print(f"  Output: {output_path}\n")

        frames = []
        frame_idx = 0
        match_ended = False
        
        # Loop bis Match endet ODER max_duration erreicht
        while frame_idx < self.total_frames:
            self.experiment.pre_step(self.dt)
            self.experiment.engine.step(self.dt)
            self.experiment.post_step(self.dt)
            
            frame = renderer.render_frame()
            frames.append(frame.tobytes())
            
            # Check ob Match beendet (für Worlds wie line_battle)
            if hasattr(self.experiment, 'is_match_finished') and self.experiment.is_match_finished():
                match_ended = True
                print(f"\n✓ Match finished at frame {frame_idx + 1} ({(frame_idx + 1) / self.fps:.1f}s)")
                if hasattr(self.experiment, 'winner') and self.experiment.winner:
                    print(f"  Winner: Ball {self.experiment.winner.index}")
                break
            
            if (frame_idx + 1) % 60 == 0 or frame_idx == 0:
                pct = (frame_idx + 1) / self.total_frames * 100
                print(f"  [{pct:5.1f}%] frame {frame_idx + 1}/{self.total_frames}", flush=True)
            
            frame_idx += 1
        
        if not match_ended:
            print(f"\n⚠️  Max duration reached ({self.duration}s)")
        
        encoder.encode_video(frames)
        encoder.finalize()

        actual_duration = (frame_idx + 1) / self.fps
        print(f"\n✓ Done – {frame_idx + 1} frames ({actual_duration:.1f}s) → {output_path}")