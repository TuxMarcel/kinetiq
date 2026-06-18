from worlds.test_drop.scene import TestDropWorld
from renderer.pygame_capturer import PygameCapturer
from pipeline.video_encoder import VideoEncoder

# Setup
world = TestDropWorld()
world.setup()

renderer = PygameCapturer(world)
encoder = VideoEncoder(1080, 1920, 60, "output/test_drop.mp4")
encoder.setup()

print("Rendering 180 frames (3 seconds @ 60fps)...")

frames = []
for i in range(180):
    world.pre_step(1/60)
    world.engine.step(1/60)
    world.post_step(1/60)
    
    frame = renderer.render_frame()
    frames.append(frame.tobytes())
    
    if (i + 1) % 60 == 0:
        print(f"  Frame {i+1}/180")

encoder.encode_video(frames)
encoder.finalize()

print("✓ Video saved to output/test_drop.mp4")