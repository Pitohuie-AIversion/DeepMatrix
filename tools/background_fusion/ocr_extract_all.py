import json
import os
from pathlib import Path

from paddleocr import PaddleOCR

SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parents[1]

ROOT = Path(os.environ.get("SLIDE_DIR", PROJECT_ROOT / "output" / "演示文稿2"))
INPUT_DIR = ROOT / "融合后单页"
OUTPUT = ROOT / "work" / "presentations" / "background-fusion" / "ocr_results.json"
SLIDE_NUMBERS = (2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 13, 14)


def normalize_result(result: object, slide_number: int) -> dict:
    payload = result.json
    if callable(payload):
        payload = payload()
    res = payload["res"]
    texts = res.get("rec_texts", [])
    scores = res.get("rec_scores", [])
    polys = res.get("rec_polys", res.get("dt_polys", []))
    boxes = res.get("rec_boxes", [])
    items = []
    for index, text in enumerate(texts):
        items.append(
            {
                "index": index,
                "text": text,
                "score": float(scores[index]),
                "poly": polys[index],
                "box": boxes[index] if index < len(boxes) else None,
            }
        )
    return {
        "slide_number": slide_number,
        "source": str(INPUT_DIR / f"幻灯片{slide_number:02d}_融合.png"),
        "items": items,
    }


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    ocr = PaddleOCR(
        text_detection_model_name="PP-OCRv5_mobile_det",
        text_recognition_model_name="PP-OCRv5_mobile_rec",
        device="cpu",
        enable_mkldnn=False,
        use_doc_orientation_classify=False,
        use_doc_unwarping=False,
        use_textline_orientation=False,
    )
    all_slides = []
    for slide_number in SLIDE_NUMBERS:
        image_path = INPUT_DIR / f"幻灯片{slide_number:02d}_融合.png"
        results = list(ocr.predict(str(image_path)))
        if not results:
            raise RuntimeError(f"OCR returned no results for slide {slide_number}")
        normalized = normalize_result(results[0], slide_number)
        all_slides.append(normalized)
        print(
            f"slide {slide_number:02d}: {len(normalized['items'])} text regions",
            flush=True,
        )
    OUTPUT.write_text(
        json.dumps({"slides": all_slides}, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(f"saved={OUTPUT}", flush=True)


if __name__ == "__main__":
    main()
