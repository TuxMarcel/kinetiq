import subprocess
import tempfile
from pathlib import Path
from typing import List


class VideoEncoder:
    def __init__(self, width: int, height: int, fps: int, output_path: str):
        self.width = width
        self.height = height
        self.fps = fps
        self.output_path = output_path
        self.temp_video = None

    def setup(self):
        self.temp_video = tempfile.NamedTemporaryFile(suffix=".mp4", delete=False)
        self.temp_video.close()

    def encode_video(self, frames: List[bytes]):
        video_cmd = [
            "ffmpeg", "-y", "-loglevel", "error",
            "-f", "rawvideo", "-pix_fmt", "rgb24",
            "-s", f"{self.width}x{self.height}",
            "-r", str(self.fps),
            "-i", "pipe:0",
            "-c:v", "libopenh264", "-b:v", "10M",
            "-an",
            self.temp_video.name,
        ]
        proc = subprocess.Popen(video_cmd, stdin=subprocess.PIPE)
        for frame in frames:
            proc.stdin.write(frame)
        proc.stdin.close()
        proc.wait()
        return proc

    def finalize(self):
        final_cmd = [
            "ffmpeg", "-y", "-loglevel", "error",
            "-i", self.temp_video.name,
            "-c:v", "copy",
            self.output_path,
        ]
        subprocess.run(final_cmd, capture_output=True)
        self.cleanup()

    def cleanup(self):
        p = Path(self.temp_video.name)
        try:
            p.unlink(missing_ok=True)
            print(f"  Deleted: {p.name}")
        except Exception as e:
            print(f"  Failed: {p.name} ({e})")