import argparse
from fractions import Fraction
import math
from pathlib import Path
import re
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory


def run_cmd(cmd, description=None):
    if description:
        print(f"\n>>> {description}")
    print(f"执行命令: {' '.join(cmd)}")
    result = subprocess.run(cmd, capture_output=True, text=True, errors="replace")
    if result.returncode != 0:
        print(f"命令执行失败:\n{result.stderr}")
        sys.exit(1)
    return result.stdout


def probe_fps(input_path):
    """Keep fractional rates (e.g. 30000/1001) when ffprobe is available."""
    if shutil.which("ffprobe"):
        result = subprocess.run(
            ["ffprobe", "-v", "error", "-select_streams", "v:0",
             "-show_entries", "stream=avg_frame_rate", "-of", "csv=p=0", str(input_path)],
            capture_output=True, text=True, errors="replace",
        )
        rate = result.stdout.strip()
        try:
            if result.returncode == 0 and Fraction(rate) > 0:
                return rate
        except (ValueError, ZeroDivisionError):
            pass

    # Some installations ship just ffmpeg.
    result = subprocess.run(
        ["ffmpeg", "-hide_banner", "-i", str(input_path)],
        capture_output=True, text=True, errors="replace",
    )
    match = re.search(r"(\d+(?:\.\d+)?) fps", result.stderr)
    return match.group(1) if match and float(match.group(1)) > 0 else "30"


def check_frames(directory, expected=None):
    """Require a non-empty sequence numbered from 1 without gaps or extras."""
    # FFmpeg's image2 reader can treat the first missing frame as normal EOF.
    count = sum(1 for _ in directory.glob("*.png"))
    if not count:
        raise SystemExit(f"未生成视频帧: {directory.name}")
    if expected is not None and count != expected:
        raise SystemExit(f"增强帧数与拆帧结果不符（应为 {expected}，实际 {count}）。")
    for number in range(1, count + 1):
        frame = directory / f"frame_{number:06d}.png"
        if not frame.is_file() or not frame.stat().st_size:
            raise SystemExit(f"视频帧缺失或为空: {directory.name}/{frame.name}")
    return count


def enhance_video(input_video, output_video=None, model="realesrgan-x4plus", scale=4, fps=None):
    input_path = Path(input_video).resolve()
    if not input_path.is_file():
        raise SystemExit(f"找不到输入视频文件: {input_path}")

    if output_video is None:
        output_path = input_path.parent / f"{input_path.stem}_enhanced{input_path.suffix}"
    else:
        output_path = Path(output_video).resolve()
    if output_path == input_path or (output_path.exists() and input_path.samefile(output_path)):
        raise SystemExit("输入和输出视频不能指向同一个文件。")
    if not output_path.parent.is_dir():
        raise SystemExit(f"找不到输出目录: {output_path.parent}")
    if fps is not None and (not math.isfinite(fps) or fps <= 0):
        raise SystemExit("帧率必须是有限正数。")
    fps_val = probe_fps(input_path) if fps is None else str(fps)

    # Keep the temporary output on the target volume for an atomic final rename.
    with TemporaryDirectory(prefix=".deepmatrix-", dir=output_path.parent) as tmp:
        temp_dir = Path(tmp)
        frames = temp_dir / "frames"
        enhanced = temp_dir / "enhanced"
        staged = temp_dir / f"result{output_path.suffix}"
        frames.mkdir()
        enhanced.mkdir()

        ffmpeg = ["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-y",
                  "-xerror", "-err_detect", "explode"]
        run_cmd(
            [*ffmpeg, "-i", str(input_path), "-map", "0:v:0", str(frames / "frame_%06d.png")],
            "【步骤 1/3】使用 FFmpeg 拆解视频帧为 PNG 图像...",
        )
        frame_count = check_frames(frames)
        run_cmd(
            ["realesrgan-ncnn-vulkan.exe", "-i", str(frames), "-o", str(enhanced),
             "-n", model, "-s", str(scale)],
            f"【步骤 2/3】使用 Real-ESRGAN 进行 AI 画质增强 (模型: {model}, 放大: {scale}x)...",
        )
        check_frames(enhanced, frame_count)
        # Map the first audio track directly when present. No intermediate AAC
        # container, extra audio extraction pass or stderr track detection.
        progress = run_cmd(
            [*ffmpeg, "-progress", "pipe:1", "-framerate", fps_val, "-i", str(enhanced / "frame_%06d.png"),
             "-i", str(input_path), "-map", "0:v:0", "-map", "1:a:0?", "-c:a", "copy",
             "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", str(staged)],
            f"【步骤 3/3】使用 FFmpeg 重新合成视频 (帧率: {fps_val} fps)...",
        )
        if not staged.is_file() or not staged.stat().st_size:
            raise SystemExit("合成视频为空，保留原输出文件。")
        # Verify the encoder's final frame count without another decode pass.
        counts = re.findall(r"^frame= *(\d+)$", progress, re.MULTILINE)
        if not progress.rstrip().endswith("progress=end") or not counts or int(counts[-1]) != frame_count:
            raise SystemExit("无法确认视频已合成全部帧，保留原输出文件。")
        staged.replace(output_path)
    print(f"视频画质修复完成！输出文件路径：\n{output_path}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="FFmpeg + Real-ESRGAN Conda 视频画质提升工具")
    parser.add_argument("input", help="输入视频路径 (例如: my_video.mp4)")
    parser.add_argument("-o", "--output", help="输出视频路径 (可选，默认增加 _enhanced 后缀)")
    parser.add_argument("-m", "--model", default="realesrgan-x4plus", choices=["realesrgan-x4plus", "realesrgan-x4plus-anime", "realesr-animevideov3", "realesrnet-x4plus"], help="AI 模型名称")
    parser.add_argument("-s", "--scale", type=int, default=4, choices=[2, 3, 4], help="放大倍数 (2/3/4)")
    parser.add_argument("--fps", type=float, help="指定帧率 (默认自动识别原视频帧率)")

    args = parser.parse_args()
    enhance_video(args.input, args.output, args.model, args.scale, args.fps)
