import os
import sys
import argparse
import subprocess
import shutil
from pathlib import Path

def run_cmd(cmd, description=None):
    if description:
        print(f"\n>>> {description}")
    print(f"执行命令: {' '.join(cmd)}")
    result = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if result.returncode != 0:
        print(f"命令执行失败:\n{result.stderr}")
        sys.exit(1)
    return result.stdout

def enhance_video(input_video, output_video=None, model="realesrgan-x4plus", scale=4, fps=None):
    input_path = Path(input_video).resolve()
    if not input_path.exists():
        print(f"错误: 找不到输入视频文件: {input_path}")
        sys.exit(1)

    if output_video is None:
        output_path = input_path.parent / f"{input_path.stem}_enhanced{input_path.suffix}"
    else:
        output_path = Path(output_video).resolve()

    temp_dir = input_path.parent / f"_temp_{input_path.stem}"
    temp_frames = temp_dir / "frames"
    temp_enhanced = temp_dir / "enhanced"
    audio_path = temp_dir / "audio.aac"

    # 清理并创建临时文件夹
    if temp_dir.exists():
        shutil.rmtree(temp_dir)
    temp_frames.mkdir(parents=True, exist_ok=True)
    temp_enhanced.mkdir(parents=True, exist_ok=True)

    try:
        # 1. 拆解图像帧
        run_cmd(
            ["ffmpeg", "-y", "-i", str(input_path), str(temp_frames / "frame_%06d.png")],
            "【步骤 1/4】使用 FFmpeg 拆解视频帧为 PNG 图像..."
        )

        # 2. 提取音频
        has_audio = False
        audio_check = subprocess.run(["ffmpeg", "-i", str(input_path)], stderr=subprocess.PIPE, text=True)
        if "Audio:" in audio_check.stderr:
            has_audio = True
            run_cmd(
                ["ffmpeg", "-y", "-i", str(input_path), "-vn", "-c:a", "copy", str(audio_path)],
                "【步骤 2/4】提取原始音频..."
            )
        else:
            print("\n>>> 【步骤 2/4】视频不含音频轨迹，跳过音频提取。")

        # 3. AI 超分重建
        realesrgan_exe = "realesrgan-ncnn-vulkan.exe"
        run_cmd(
            [realesrgan_exe, "-i", str(temp_frames), "-o", str(temp_enhanced), "-n", model, "-s", str(scale)],
            f"【步骤 3/4】使用 Real-ESRGAN 进行 AI 画质增强 (模型: {model}, 放大: {scale}x)..."
        )

        # 4. 重新合成视频
        if fps is None:
            # 自动探测帧率
            probe_cmd = ["ffmpeg", "-i", str(input_path)]
            probe_res = subprocess.run(probe_cmd, stderr=subprocess.PIPE, text=True)
            import re
            fps_match = re.search(r'(\d+(?:\.\d+)?) fps', probe_res.stderr)
            fps_val = fps_match.group(1) if fps_match else "30"
        else:
            fps_val = str(fps)

        encode_cmd = ["ffmpeg", "-y", "-framerate", fps_val, "-i", str(temp_enhanced / "frame_%06d.png")]
        if has_audio and audio_path.exists():
            encode_cmd.extend(["-i", str(audio_path), "-c:a", "copy"])
        encode_cmd.extend(["-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", str(output_path)])

        run_cmd(encode_cmd, f"【步骤 4/4】使用 FFmpeg 重新合成为高清视频 (帧率: {fps_val} fps)...")

        print(f"\n==========================================")
        print(f"🎉 视频画质修复完成！输出文件路径：\n{output_path}")
        print(f"==========================================")

    finally:
        # 清理临时目录
        if temp_dir.exists():
            shutil.rmtree(temp_dir)
            print("临时工作目录已自动清理。")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="FFmpeg + Real-ESRGAN Conda 视频画质提升工具")
    parser.add_argument("input", help="输入视频路径 (例如: my_video.mp4)")
    parser.add_argument("-o", "--output", help="输出视频路径 (可选，默认增加 _enhanced 后缀)")
    parser.add_argument("-m", "--model", default="realesrgan-x4plus", choices=["realesrgan-x4plus", "realesrgan-x4plus-anime", "realesr-animevideov3", "realesrnet-x4plus"], help="AI 模型名称")
    parser.add_argument("-s", "--scale", type=int, default=4, choices=[2, 3, 4], help="放大倍数 (2/3/4)")
    parser.add_argument("--fps", type=float, help="指定帧率 (默认自动识别原视频帧率)")

    args = parser.parse_args()
    enhance_video(args.input, args.output, args.model, args.scale, args.fps)
