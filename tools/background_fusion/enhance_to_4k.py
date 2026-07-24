import os
from pathlib import Path
from PIL import Image, ImageEnhance, ImageFilter

SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parents[1]

ROOT = Path(os.environ.get("SLIDE_DIR", PROJECT_ROOT / "output" / "演示文稿2"))
SOURCE = ROOT / "融合后单页"
OUTPUT = ROOT / "融合后单页_4K"
TARGET_SIZE = (3840, 2160)


def main() -> None:
    OUTPUT.mkdir(parents=True, exist_ok=True)
    files = sorted(SOURCE.glob("幻灯片*_融合.png"))
    if not files:
        raise RuntimeError("未找到融合后的单页 PNG。")

    for source_path in files:
        with Image.open(source_path) as image:
            rgb = image.convert("RGB")
            upscaled = rgb.resize(TARGET_SIZE, Image.Resampling.LANCZOS)
            sharpened = upscaled.filter(
                ImageFilter.UnsharpMask(radius=1.35, percent=115, threshold=2)
            )
            enhanced = ImageEnhance.Contrast(sharpened).enhance(1.015)
            output_path = OUTPUT / source_path.name.replace("_融合", "_融合_4K")
            enhanced.save(
                output_path,
                format="PNG",
                optimize=True,
                compress_level=7,
                dpi=(144, 144),
            )
            print(f"{source_path.name} -> {output_path.name}")


if __name__ == "__main__":
    main()
