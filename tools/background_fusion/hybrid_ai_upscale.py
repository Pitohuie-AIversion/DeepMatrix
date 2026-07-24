import os
from pathlib import Path
from PIL import Image, ImageChops, ImageEnhance, ImageFilter, ImageOps

SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parents[1]

ROOT = Path(os.environ.get("SLIDE_DIR", PROJECT_ROOT / "output" / "演示文稿2"))
SOURCE_DIR = ROOT / "融合后单页"
OUTPUT_DIR = ROOT / "融合后单页_AI超分4K"
AI_ROOT = Path(os.environ.get("REALESRGAN_DIR", r"C:\Users\Administrator\.codex\ai_models\realesrgan-ncnn-vulkan"))
FINAL_SIZE = (3840, 2160)
WORKING_SIZE = (5120, 2880)
SLIDE_NUMBERS = (2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 13, 14)


def build_ai_weight_mask(base_5k: Image.Image) -> Image.Image:
    gray = ImageOps.grayscale(base_5k)
    edge = gray.filter(ImageFilter.FIND_EDGES)
    edge = ImageOps.autocontrast(edge, cutoff=(1, 2))
    edge = edge.point(lambda p: min(255, int(p * 2.6)))
    edge = edge.filter(ImageFilter.MaxFilter(9))
    edge = edge.filter(ImageFilter.GaussianBlur(1.4))

    # Flat/photo regions use more AI detail; text and line edges remain close
    # to the deterministic Lanczos source so glyphs and routing stay exact.
    return edge.point(lambda p: max(24, min(142, 142 - int(p * 0.46))))


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    for index, number in enumerate(SLIDE_NUMBERS):
        source_path = SOURCE_DIR / f"幻灯片{number:02d}_融合.png"
        ai_batch = "batch1_out" if index < 6 else "batch2_out"
        ai_path = AI_ROOT / ai_batch / f"slide{number:02d}.png"
        if not source_path.exists() or not ai_path.exists():
            print(f"Skipping slide {number:02d}: missing source or AI image")
            continue

        with Image.open(source_path) as source_image, Image.open(ai_path) as ai_image:
            source_rgb = source_image.convert("RGB")
            base_5k = source_rgb.resize(WORKING_SIZE, Image.Resampling.LANCZOS)
            ai_5k = ai_image.convert("RGB")
            if ai_5k.size != WORKING_SIZE:
                ai_5k = ai_5k.resize(WORKING_SIZE, Image.Resampling.LANCZOS)

            mask = build_ai_weight_mask(base_5k)
            hybrid_5k = Image.composite(ai_5k, base_5k, mask)
            hybrid_4k = hybrid_5k.resize(FINAL_SIZE, Image.Resampling.LANCZOS)
            hybrid_4k = hybrid_4k.filter(
                ImageFilter.UnsharpMask(radius=0.55, percent=38, threshold=3)
            )
            hybrid_4k = ImageEnhance.Contrast(hybrid_4k).enhance(1.008)

            output_path = OUTPUT_DIR / f"幻灯片{number:02d}_融合_AI超分4K.png"
            hybrid_4k.save(
                output_path,
                format="PNG",
                optimize=True,
                compress_level=7,
                dpi=(144, 144),
            )
            print(f"slide {number:02d} -> {output_path.name}")


if __name__ == "__main__":
    main()
