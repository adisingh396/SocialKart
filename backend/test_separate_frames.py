import subprocess
import tempfile
import unittest
from pathlib import Path

import imageio_ffmpeg

from separate_frames import video_to_frames


class FrameSampling(unittest.TestCase):
    def test_sampling_keeps_short_clips_and_limits_long_ones(self):
        with tempfile.TemporaryDirectory() as tmp:
            for rate, duration, expected in [(4, 1, 4), (10, 60, 300)]:
                with self.subTest(rate=rate):
                    clip = Path(tmp) / "clip.mp4"
                    subprocess.run([
                        imageio_ffmpeg.get_ffmpeg_exe(), "-loglevel", "error", "-y",
                        "-f", "lavfi", "-i", f"testsrc2=size=32x32:rate={rate}:duration={duration}",
                        "-c:v", "mpeg4", str(clip),
                    ], check=True)
                    video_to_frames(str(clip), tmp, str(rate))
                    frames = list((Path(tmp) / f"output_frames_{rate}").glob("frame_*.png"))
                    self.assertEqual(len(frames), expected)
