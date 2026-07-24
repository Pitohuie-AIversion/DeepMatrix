import json
import os
from pathlib import Path

import cv2
import numpy as np

SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parents[1]

ROOT = Path(os.environ.get("SLIDE_DIR", PROJECT_ROOT / "output" / "演示文稿2"))
WORK = ROOT / "work" / "presentations" / "background-fusion"
SOURCE = ROOT / "融合后单页_AI超分4K" / "幻灯片09_融合_AI超分4K.png"
MANIFEST = WORK / "text_manifest_draft.json"
OUT = WORK / "cleanup_tests"
SCALE = 3


def save(path: Path, image: np.ndarray) -> None:
    ok, encoded = cv2.imencode(".png", image)
    if not ok:
        raise RuntimeError(path)
    encoded.tofile(str(path))


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    raw = np.fromfile(str(SOURCE), dtype=np.uint8)
    image = cv2.imdecode(raw, cv2.IMREAD_COLOR)
    draft = json.loads(MANIFEST.read_text(encoding="utf-8"))
    slide = next(s for s in draft["slides"] if int(s["slide_number"]) == 9)

    mask = np.zeros(image.shape[:2], dtype=np.uint8)
    for item in slide["items"]:
        x1, y1, x2, y2 = [int(v * SCALE) for v in item["box"]]
        pad_x = max(3, int((x2 - x1) * 0.012))
        pad_y = max(3, int((y2 - y1) * 0.06))
        cv2.rectangle(
            mask,
            (max(0, x1 - pad_x), max(0, y1 - pad_y)),
            (min(image.shape[1] - 1, x2 + pad_x), min(image.shape[0] - 1, y2 + pad_y)),
            255,
            thickness=-1,
        )

    for radius in (7, 15, 25):
        telea = cv2.inpaint(image, mask, radius, cv2.INPAINT_TELEA)
        save(OUT / f"slide09_fullrect_telea_r{radius}.png", telea)
    ns = cv2.inpaint(image, mask, 15, cv2.INPAINT_NS)
    save(OUT / "slide09_fullrect_ns_r15.png", ns)


if __name__ == "__main__":
    main()
