import contextlib
import io
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
from unittest.mock import patch

import video_enhance as video


def write_frames(command, contents=(b"a", b"b", b"c")):
    destination = (Path(command[-1]).parent if command[0] == "ffmpeg"
                   else Path(command[command.index("-o") + 1]))
    for number, data in enumerate(contents, 1):
        if data is not None:
            (destination / f"frame_{number:06d}.png").write_bytes(data)


class VideoTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.source = self.root / "input.mp4"
        self.source.write_bytes(b"input")
        self.output = self.root / "input_enhanced.mp4"
        self.output.write_bytes(b"old")
        self.sentinel = self.root / "_temp_input" / "user.txt"
        self.sentinel.parent.mkdir()
        self.sentinel.write_bytes(b"keep")

    def tearDown(self):
        self.assertEqual(self.source.read_bytes(), b"input")
        self.assertEqual(self.sentinel.read_bytes(), b"keep")
        self.assertFalse(list(self.root.glob(".deepmatrix-*")))

    def test_reject_unsafe_arguments_before_running_tools(self):
        with patch.object(video, "run_cmd") as run:
            for kwargs in ({"output_video": self.source}, {"fps": 0}, {"fps": float("nan")}):
                with self.assertRaises(SystemExit):
                    video.enhance_video(self.source, **kwargs)
            run.assert_not_called()

    @patch.object(video, "run_cmd")
    def test_invalid_frames_stop_before_next_stage(self, run):
        def generate(command, _):
            if run.call_count == stage:
                write_frames(command, frames)
            else:
                write_frames(command)

        run.side_effect = generate
        for stage, frames in (
            (1, ()), (1, (b"a", None, b"c")), (1, (b"a", b"")),
            (2, ()), (2, (b"a", b"b")), (2, (b"a", b"", b"c")),
            (2, (b"a", None, b"c", b"d")), (2, (b"a", b"b", b"c", b"d")),
        ):
            with self.subTest(stage=stage, frames=frames):
                run.reset_mock()
                with self.assertRaises(SystemExit):
                    video.enhance_video(self.source, fps=24)
                self.assertEqual(run.call_count, stage)
                self.assertEqual(self.output.read_bytes(), b"old")

    @patch.object(video, "run_cmd")
    def test_partial_or_missing_output_never_replaces_previous_result(self, run):
        def encode(command, _):
            if "-framerate" not in command:
                return write_frames(command)
            if mode != "missing":
                Path(command[-1]).write_bytes(b"partial")
            if mode == "failed":
                raise SystemExit(1)
            return {
                "missing": "frame=3\nprogress=end\n",
                "short": "frame=2\nprogress=end\n",
                "unfinished": "frame=3\nprogress=continue\n",
                "unknown": "",
            }[mode]

        run.side_effect = encode
        for mode in ("failed", "missing", "short", "unfinished", "unknown"):
            with self.subTest(mode=mode):
                run.reset_mock()
                with self.assertRaises(SystemExit):
                    video.enhance_video(self.source, fps=24)
                self.assertEqual(run.call_count, 3)
                self.assertEqual(self.output.read_bytes(), b"old")

    @patch.object(video, "run_cmd")
    def test_direct_optional_audio_and_fractional_rate(self, run):
        def encode(command, _):
            if "-framerate" in command:
                Path(command[-1]).write_bytes(b"new")
                return "frame=1\nprogress=continue\nframe=3\nprogress=end\n"
            write_frames(command)

        run.side_effect = encode
        probe = subprocess.CompletedProcess([], 0, stdout="30000/1001\n")
        with patch.object(shutil, "which", return_value="ffprobe"), \
                patch.object(subprocess, "run", return_value=probe) as probe_run:
            video.enhance_video(self.source)
        probe_run.assert_called_once()
        self.assertEqual(run.call_count, 3)
        command = run.call_args.args[0]
        self.assertIn("-xerror", run.call_args_list[0].args[0])
        self.assertIn("-xerror", command)
        self.assertIn("1:a:0?", command)
        self.assertIn("30000/1001", command)
        self.assertEqual(self.output.read_bytes(), b"new")

    @patch.object(shutil, "which", return_value=None)
    def test_ffmpeg_only_rate_detection(self, _):
        probe = subprocess.CompletedProcess([], 1, stderr="Video: h264, 29.97 fps,")
        with patch.object(subprocess, "run", return_value=probe):
            self.assertEqual(video.probe_fps(self.source), "29.97")

    def simulate_upscaler(self, fault=None):
        real_run = video.run_cmd

        def passthrough(command, description):
            if command[0] == "realesrgan-ncnn-vulkan.exe":
                source = Path(command[command.index("-i") + 1])
                dest = Path(command[command.index("-o") + 1])
                for frame in source.glob("*.png"):
                    if fault and frame.name == "frame_000004.png":
                        if fault == "corrupt":
                            (dest / frame.name).write_bytes(b"not a PNG")
                        continue
                    shutil.copyfile(frame, dest / frame.name)
            else:
                return real_run(command, description)

        return patch.object(video, "run_cmd", side_effect=passthrough)

    @unittest.skipUnless(shutil.which("ffmpeg"), "FFmpeg integration test")
    def test_ffmpeg_missing_or_corrupt_frame_preserves_previous_video(self):
        source = self.root / "test clip.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i",
                        "color=s=32x32:r=8:d=1", "-c:v", "libx264", str(source)], check=True)
        original = source.read_bytes()
        for fault in ("missing", "corrupt"):
            with self.subTest(fault=fault), self.simulate_upscaler(fault) as run, \
                    contextlib.redirect_stdout(io.StringIO()):
                with self.assertRaises(SystemExit) as failure:
                    video.enhance_video(source, self.output, fps=8)
                self.assertEqual(run.call_count, 2 if fault == "missing" else 3)
                if fault == "corrupt":
                    self.assertEqual(failure.exception.code, 1)  # FFmpeg rejected the PNG.
                self.assertEqual(source.read_bytes(), original)
                self.assertEqual(self.output.read_bytes(), b"old")
                self.assertFalse(list(self.root.glob(".deepmatrix-*")))

    @unittest.skipUnless(shutil.which("ffmpeg"), "FFmpeg integration test")
    def test_ffmpeg_round_trip_with_identity_upscaler(self):
        for audio in (False, True):
            with self.subTest(audio=audio):
                source = self.root / "test.mkv"
                output = self.root / "test_enhanced.mkv"
                command = ["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "color=s=32x32:r=5:d=1"]
                if audio:
                    command.extend(["-f", "lavfi", "-i", "anullsrc=r=8000:cl=mono:d=1", "-c:a", "pcm_s16le"])
                subprocess.run([*command, "-c:v", "libx264", str(source)], check=True)
                original = source.read_bytes()
                with self.simulate_upscaler(), contextlib.redirect_stdout(io.StringIO()):
                    video.enhance_video(source)
                self.assertEqual(source.read_bytes(), original)
                decoded = subprocess.check_output(
                    ["ffmpeg", "-v", "error", "-i", str(output), "-pix_fmt", "gray", "-f", "rawvideo", "-"]
                )
                self.assertEqual(len(decoded), 32 * 32 * 5)
                if audio:
                    pcm = subprocess.check_output(
                        ["ffmpeg", "-v", "error", "-i", str(output), "-map", "0:a", "-c:a", "copy", "-f", "s16le", "-"]
                    )
                    self.assertEqual(pcm, bytes(8000 * 2))
