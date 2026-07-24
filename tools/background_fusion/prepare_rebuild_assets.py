import json
import math
import os
from collections import Counter
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parents[1]

ROOT = Path(os.environ.get("SLIDE_DIR", PROJECT_ROOT / "output" / "演示文稿2"))
WORK = ROOT / "work" / "presentations" / "background-fusion"
SOURCE_1X_DIR = ROOT / "融合后单页"
SOURCE_4K_DIR = ROOT / "融合后单页_AI超分4K"
OUTPUT_DIR = ROOT / "文字重制底图_4K"
DRAFT_MANIFEST = WORK / "text_manifest_draft.json"
FINAL_MANIFEST = WORK / "text_manifest.json"
SCALE_4K = 3

CORRECTIONS = {
    "世界模型把多模态观测转化为可决策的环境状态;":
        "世界模型把多模态观测转化为可决策的环境状态；",
    "3，环境变化或装备异常时实现秒级动态重规划。":
        "3.环境变化或装备异常时实现秒级动态重规划。",
    "知识库让一次性作业数据成淀为可复用的企业能力；":
        "知识库让一次性作业数据沉淀为可复用的企业能力；",
    "三任务优先级": "任务优先级",
    "自剩余能源": "剩余能源",
}


def quantized_color_stats(crop_rgb: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    pixels = crop_rgb.reshape(-1, 3)
    quantized = (pixels // 24) * 24 + 12
    tuples = [tuple(map(int, row)) for row in quantized]
    counts = Counter(tuples)
    bg_tuple, bg_count = counts.most_common(1)[0]
    bg = np.array(bg_tuple, dtype=np.float32)

    total = max(1, len(tuples))
    candidates = []
    for color_tuple, count in counts.items():
        if color_tuple == bg_tuple or count < max(3, int(total * 0.006)):
            continue
        color = np.array(color_tuple, dtype=np.float32)
        distance = float(np.linalg.norm(color - bg))
        if distance < 30:
            continue
        score = math.sqrt(count) * (distance ** 1.25)
        candidates.append((score, color))

    if not candidates:
        text = np.array([0, 0, 0] if bg.mean() > 145 else [255, 255, 255])
    else:
        text = max(candidates, key=lambda value: value[0])[1]
    return bg, text


def estimate_text_color(source_rgb: np.ndarray, box: list[int]) -> str:
    x1, y1, x2, y2 = box
    crop = source_rgb[max(0, y1):y2, max(0, x1):x2]
    if crop.size == 0:
        return "#0B5EA8"
    luminance = (
        crop[:, :, 0].astype(np.float32) * 0.2126
        + crop[:, :, 1].astype(np.float32) * 0.7152
        + crop[:, :, 2].astype(np.float32) * 0.0722
    )
    if float(np.median(luminance)) < 112:
        return "#FFFFFF"
    _, text = quantized_color_stats(crop)
    rgb = np.clip(text, 0, 255).astype(np.uint8)
    return f"#{rgb[0]:02X}{rgb[1]:02X}{rgb[2]:02X}"


def build_text_mask(
    image_bgr: np.ndarray,
    box: list[int],
    text_hex: str,
) -> np.ndarray:
    height, width = image_bgr.shape[:2]
    x1, y1, x2, y2 = [int(value * SCALE_4K) for value in box]
    mask = np.zeros((height, width), dtype=np.uint8)
    pad_x = max(3, int((x2 - x1) * 0.012))
    pad_y = max(3, int((y2 - y1) * 0.06))
    cv2.rectangle(
        mask,
        (max(0, x1 - pad_x), max(0, y1 - pad_y)),
        (min(width - 1, x2 + pad_x), min(height - 1, y2 + pad_y)),
        255,
        thickness=-1,
    )
    return mask


def item_style(text: str, box: list[int], color: str) -> dict:
    x1, y1, x2, y2 = box
    height = y2 - y1
    width = x2 - x1
    compact_length = len(text.replace(" ", ""))
    bold = (
        height >= 20
        or y1 < 72
        or (height >= 17 and compact_length <= 20)
    )
    font_size = max(18.0, round(height * 1.76, 1))
    return {
        "left": round(x1 * 2 - 3, 1),
        "top": round(y1 * 2 - 4, 1),
        "width": round(width * 2 + 18, 1),
        "height": round(height * 2 + 10, 1),
        "fontSize": font_size,
        "color": color,
        "bold": bold,
        "typeface": "Microsoft YaHei",
    }


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    draft = json.loads(DRAFT_MANIFEST.read_text(encoding="utf-8"))
    final_manifest = {"slide_size": [2560, 1440], "slides": []}

    for slide in draft["slides"]:
        number = int(slide["slide_number"])
        source_1x_path = SOURCE_1X_DIR / f"幻灯片{number:02d}_融合.png"
        source_4k_path = SOURCE_4K_DIR / f"幻灯片{number:02d}_融合_AI超分4K.png"
        output_path = OUTPUT_DIR / f"幻灯片{number:02d}_文字清理底图_4K.png"

        source_rgb = np.array(Image.open(source_1x_path).convert("RGB"))
        image_bytes = np.fromfile(str(source_4k_path), dtype=np.uint8)
        image_bgr = cv2.imdecode(image_bytes, cv2.IMREAD_COLOR)
        if image_bgr is None:
            raise RuntimeError(f"Unable to read {source_4k_path}")

        combined_mask = np.zeros(image_bgr.shape[:2], dtype=np.uint8)
        final_items = []
        for item in slide["items"]:
            text = CORRECTIONS.get(item["text"], item["text"])
            box = [int(value) for value in item["box"]]
            color = estimate_text_color(source_rgb, box)
            combined_mask = cv2.bitwise_or(
                combined_mask,
                build_text_mask(image_bgr, box, color),
            )
            final_items.append(
                {
                    "text": text,
                    "score": item["score"],
                    "source_box": box,
                    "style": item_style(text, box, color),
                }
            )

        cleaned = cv2.inpaint(image_bgr, combined_mask, 15, cv2.INPAINT_TELEA)
        encoded_ok, encoded = cv2.imencode(".png", cleaned)
        if not encoded_ok:
            raise RuntimeError(f"Unable to encode {output_path}")
        encoded.tofile(str(output_path))

        final_manifest["slides"].append(
            {
                "slide_number": number,
                "background": str(output_path),
                "items": final_items,
            }
        )
        print(
            f"slide {number:02d}: cleaned {len(final_items)} text regions",
            flush=True,
        )

    FINAL_MANIFEST.write_text(
        json.dumps(final_manifest, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(f"saved={FINAL_MANIFEST}", flush=True)


if __name__ == "__main__":
    main()
