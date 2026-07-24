import json
import os
import re
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parents[1]

ROOT = Path(os.environ.get("SLIDE_DIR", PROJECT_ROOT / "output" / "演示文稿2"))
WORK = ROOT / "work" / "presentations" / "background-fusion"
OCR_RESULTS = WORK / "ocr_results.json"
OUTPUT_JSON = WORK / "text_manifest_draft.json"
OUTPUT_TXT = WORK / "selected_texts.txt"


def bounds(poly: list[list[int]]) -> tuple[int, int, int, int]:
    xs = [int(point[0]) for point in poly]
    ys = [int(point[1]) for point in poly]
    return min(xs), min(ys), max(xs), max(ys)


def is_meaningful(text: str) -> bool:
    compact = re.sub(r"\s+", "", text)
    if not compact:
        return False
    if len(compact) == 1 and compact not in {"中", "高", "低"}:
        return False
    return bool(re.search(r"[\u4e00-\u9fffA-Za-z0-9]", compact))


def should_rebuild(item: dict) -> bool:
    text = item["text"].strip()
    score = float(item["score"])
    x1, y1, x2, y2 = bounds(item["poly"])
    width = x2 - x1
    height = y2 - y1

    if score < 0.965 or not is_meaningful(text):
        return False
    if x1 < 285 and y1 < 72:
        return False
    if y1 > 640:
        return False
    if text.startswith(("•", "·")) and height < 17:
        return False

    if height >= 20:
        return True
    if y1 < 125 and height >= 12 and width >= 45:
        return True
    if x1 < 430 and height >= 12 and width >= 55:
        return True
    if height >= 17 and width >= 55 and len(text) <= 26:
        return True
    if height >= 15 and width >= 140:
        return True
    return False


def main() -> None:
    data = json.loads(OCR_RESULTS.read_text(encoding="utf-8"))
    manifest = {"slides": []}
    report_lines = []

    for slide in data["slides"]:
        selected = []
        for item in slide["items"]:
            if not should_rebuild(item):
                continue
            x1, y1, x2, y2 = bounds(item["poly"])
            selected.append(
                {
                    "text": item["text"].strip(),
                    "score": item["score"],
                    "box": [x1, y1, x2, y2],
                    "source_index": item["index"],
                }
            )
        manifest["slides"].append(
            {
                "slide_number": slide["slide_number"],
                "source": slide["source"],
                "items": selected,
            }
        )
        report_lines.append(
            f"=== 幻灯片{slide['slide_number']:02d} | {len(selected)} 项 ==="
        )
        for item in selected:
            report_lines.append(
                f"{item['score']:.3f}\t{item['box']}\t{item['text']}"
            )
        report_lines.append("")

    OUTPUT_JSON.write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    OUTPUT_TXT.write_text("\n".join(report_lines), encoding="utf-8")
    print(f"saved={OUTPUT_JSON}")
    print(f"saved={OUTPUT_TXT}")
    print(
        "counts="
        + ", ".join(
            f"{slide['slide_number']}:{len(slide['items'])}"
            for slide in manifest["slides"]
        )
    )


if __name__ == "__main__":
    main()
