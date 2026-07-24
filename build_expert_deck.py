from __future__ import annotations

import base64
import html
import math
import mimetypes
import re
import sys
from pathlib import Path

from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


ROOT = Path(__file__).resolve().parent
OUT = ROOT / "output"
CACHE = OUT / ".expert_assets"
PIC = ROOT / "pic"
ROBOT = PIC / "robot-pic"
SOFT = PIC / "software-demo-pic"
GEN = PIC / "generated-pic"
VIDEO = ROOT / "video"
SEAGENT = ROOT / "seagent1.0"

OUTPUT_PPTX = OUT / "DeepMatrix_30页专家汇报版_20260721.pptx"
OUTPUT_HTML = OUT / "DeepMatrix_30页专家汇报版_20260721.html"
SPEECH_MD = ROOT / "DeepMatrix_完整演讲话术脚本.md"

FONT = "Microsoft YaHei"
BG = RGBColor(0, 0, 0)
CARD = RGBColor(18, 18, 22)
CARD_ALT = RGBColor(24, 27, 35)
BORDER = RGBColor(49, 53, 65)
WHITE = RGBColor(248, 248, 250)
SILVER = RGBColor(166, 170, 182)
MUTED = RGBColor(109, 115, 130)
CYAN = RGBColor(90, 200, 250)
BLUE = RGBColor(30, 124, 240)
GREEN = RGBColor(48, 209, 88)
AMBER = RGBColor(255, 184, 48)
RED = RGBColor(255, 69, 58)
PURPLE = RGBColor(175, 110, 255)


def parse_speaker_notes(path: Path) -> dict[int, str]:
    notes: dict[int, list[str]] = {}
    page = None
    for raw in path.read_text(encoding="utf-8").splitlines():
        match = re.match(r"^#### P(\d+)\s+", raw)
        if match:
            page = int(match.group(1))
            notes[page] = []
            continue
        if page is not None:
            quote = re.match(r"^\s*>\s?(.*)$", raw)
            if quote:
                text = re.sub(r"\*\*([^*]+)\*\*", r"\1", quote.group(1)).strip()
                if text:
                    notes[page].append(text)
    return {page: "\n\n".join(lines) for page, lines in notes.items()}


def optimize_image(path: Path, max_size: tuple[int, int] = (1800, 1100), quality: int = 88) -> Path:
    CACHE.mkdir(parents=True, exist_ok=True)
    target = CACHE / f"{path.stem}_{max_size[0]}x{max_size[1]}.jpg"
    if target.exists() and target.stat().st_mtime >= path.stat().st_mtime:
        return target
    with Image.open(path) as source:
        image = source.convert("RGB")
        image.thumbnail(max_size, Image.Resampling.LANCZOS)
        canvas = Image.new("RGB", image.size, (18, 18, 22))
        canvas.paste(image)
        canvas.save(target, "JPEG", quality=quality, optimize=True)
    return target


def text_box(slide, text, x, y, w, h, size=12, color=WHITE, bold=False,
             align=PP_ALIGN.LEFT, valign=MSO_ANCHOR.TOP, margin=0.04,
             font=FONT):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.clear()
    tf.word_wrap = True
    tf.vertical_anchor = valign
    tf.margin_left = Inches(margin)
    tf.margin_right = Inches(margin)
    tf.margin_top = Inches(margin)
    tf.margin_bottom = Inches(margin)
    p = tf.paragraphs[0]
    p.text = text
    p.alignment = align
    p.font.name = font
    p.font.size = Pt(size)
    p.font.bold = bold
    p.font.color.rgb = color
    p.space_after = Pt(0)
    return box


def card(slide, x, y, w, h, fill=CARD, border=BORDER, radius=0.15):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill
    shape.line.color.rgb = border
    shape.line.width = Pt(0.85)
    try:
        shape.adjustments[0] = radius
    except Exception:
        pass
    return shape


def pill(slide, text, x, y, w, color=CYAN, fill=CARD_ALT, size=9):
    shape = card(slide, x, y, w, 0.34, fill=fill, border=color, radius=0.45)
    tf = shape.text_frame
    tf.clear()
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = Inches(0.06)
    tf.margin_right = Inches(0.06)
    tf.margin_top = 0
    tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.text = text
    p.alignment = PP_ALIGN.CENTER
    p.font.name = FONT
    p.font.size = Pt(size)
    p.font.bold = True
    p.font.color.rgb = color
    return shape


def add_picture_contain(slide, path: Path, x, y, w, h, pad=0.06):
    source = optimize_image(path)
    with Image.open(source) as image:
        iw, ih = image.size
    scale = min((w - pad * 2) / iw, (h - pad * 2) / ih)
    pw, ph = iw * scale, ih * scale
    return slide.shapes.add_picture(
        str(source), Inches(x + (w - pw) / 2), Inches(y + (h - ph) / 2),
        width=Inches(pw), height=Inches(ph)
    )


def add_picture_cover(slide, path: Path, x, y, w, h):
    source = optimize_image(path, (1920, 1200), 90)
    with Image.open(source) as image:
        iw, ih = image.size
    image_ratio = iw / ih
    box_ratio = w / h
    if image_ratio >= box_ratio:
        ph = h
        pw = h * image_ratio
    else:
        pw = w
        ph = w / image_ratio
    return slide.shapes.add_picture(
        str(source), Inches(x + (w - pw) / 2), Inches(y + (h - ph) / 2),
        width=Inches(pw), height=Inches(ph)
    )


def add_background(prs, slide, accent=CYAN):
    bg = slide.background.fill
    bg.solid()
    bg.fore_color.rgb = BG
    band = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(0.07), prs.slide_height)
    band.fill.solid()
    band.fill.fore_color.rgb = accent
    band.line.fill.background()
    glow = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(10.9), Inches(-1.35), Inches(4.2), Inches(4.2))
    glow.fill.solid()
    glow.fill.fore_color.rgb = RGBColor(6, 25, 43)
    glow.line.fill.background()
    return slide


def add_chrome(prs, slide, title, section, page, accent=CYAN):
    add_background(prs, slide, accent)
    text_box(slide, section.upper(), 0.72, 0.33, 8.3, 0.28, 9, accent, True)
    title_size = 28 if len(title) <= 27 else 24 if len(title) <= 36 else 21
    text_box(slide, title, 0.7, 0.66, 11.65, 0.67, title_size, WHITE, True)
    text_box(slide, f"{page:02d}", 12.2, 0.38, 0.48, 0.35, 10, SILVER, True, PP_ALIGN.RIGHT)
    footer = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.72), Inches(7.12), Inches(11.9), Inches(0.012))
    footer.fill.solid()
    footer.fill.fore_color.rgb = BORDER
    footer.line.fill.background()
    text_box(slide, "DeepMatrix · EXPERT REVIEW EDITION · 2026.07", 0.74, 7.18, 8.5, 0.18, 7.5, MUTED)
    return slide


def add_notes(slide, note: str):
    if not note:
        return
    tf = slide.notes_slide.notes_text_frame
    tf.text = note


def add_bento_card(slide, x, y, w, h, label, title, body, accent=CYAN,
                   badge=None, image: Path | None = None, fill=CARD):
    card(slide, x, y, w, h, fill=fill, border=BORDER)
    text_box(slide, label.upper(), x + 0.18, y + 0.16, w - 0.36, 0.26, 8.5, accent, True)
    if badge:
        badge_w = max(0.72, min(1.2, len(badge) * 0.16 + 0.35))
        pill(slide, badge, x + w - badge_w - 0.16, y + 0.12, badge_w, accent)
    if image:
        add_picture_contain(slide, image, x + 0.12, y + 0.48, w - 0.24, h * 0.46)
        title_y = y + h * 0.59
        body_y = y + h * 0.73
    else:
        title_y = y + 0.55
        body_y = y + 1.12
    title_size = 15 if len(title) <= 14 else 13
    text_box(slide, title, x + 0.18, title_y, w - 0.36, 0.54, title_size, WHITE, True)
    text_box(slide, body, x + 0.18, body_y, w - 0.36, max(0.5, y + h - body_y - 0.16), 10.5, SILVER)


def add_bento_grid(slide, items, cols=3, x=0.72, y=1.55, w=11.9, h=5.35, gap=0.18):
    rows = math.ceil(len(items) / cols)
    cw = (w - gap * (cols - 1)) / cols
    ch = (h - gap * (rows - 1)) / rows
    for idx, item in enumerate(items):
        row, col = divmod(idx, cols)
        add_bento_card(slide, x + col * (cw + gap), y + row * (ch + gap), cw, ch, **item)


def add_flow(slide, items, y=2.0, h=3.65, accent=CYAN):
    gap = 0.36
    x0, total_w = 0.72, 11.9
    cw = (total_w - gap * (len(items) - 1)) / len(items)
    for idx, item in enumerate(items):
        add_bento_card(slide, x0 + idx * (cw + gap), y, cw, h, **item)
        if idx < len(items) - 1:
            arrow = slide.shapes.add_shape(
                MSO_SHAPE.CHEVRON,
                Inches(x0 + idx * (cw + gap) + cw + 0.05), Inches(y + h / 2 - 0.18),
                Inches(0.25), Inches(0.36)
            )
            arrow.fill.solid()
            arrow.fill.fore_color.rgb = accent
            arrow.line.fill.background()


def add_section_band(slide, text, y=6.36, color=CYAN):
    shape = card(slide, 0.72, y, 11.9, 0.48, fill=RGBColor(10, 20, 30), border=color)
    tf = shape.text_frame
    tf.clear()
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.text = text
    p.alignment = PP_ALIGN.CENTER
    p.font.name = FONT
    p.font.size = Pt(10.5)
    p.font.bold = True
    p.font.color.rgb = color


def add_movie_or_link(slide, movie: Path, poster: Path, x, y, w, h):
    poster_opt = optimize_image(poster, (1400, 900), 88)
    try:
        return slide.shapes.add_movie(
            str(movie), Inches(x), Inches(y), Inches(w), Inches(h),
            poster_frame_image=str(poster_opt), mime_type="video/mp4"
        )
    except Exception:
        pic = add_picture_cover(slide, poster_opt, x, y, w, h)
        pic.click_action.hyperlink.address = movie.resolve().as_uri()
        return pic


def data_uri(path: Path) -> str:
    mime = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
    return f"data:{mime};base64,{base64.b64encode(path.read_bytes()).decode('ascii')}"


def build_html(prs, meta, images_by_page, videos_by_page):
    slides_html = []
    for idx, slide in enumerate(prs.slides, start=1):
        title, section = meta[idx]
        blocks = []
        seen = set()
        for shape in slide.shapes:
            if not getattr(shape, "has_text_frame", False):
                continue
            text = shape.text.strip()
            if not text or text in seen or text == title or text == section.upper() or text == f"{idx:02d}":
                continue
            if text.startswith("DeepMatrix · EXPERT"):
                continue
            seen.add(text)
            parts = text.splitlines()
            head = html.escape(parts[0])
            body = "<br>".join(html.escape(line) for line in parts[1:])
            blocks.append(f'<article class="card"><h3>{head}</h3><p>{body}</p></article>')
        media = ""
        if idx in images_by_page:
            media_items = []
            for path in images_by_page[idx]:
                optimized = optimize_image(path, (1400, 900), 86)
                media_items.append(f'<img src="{data_uri(optimized)}" alt="{html.escape(path.stem)}">')
            media = f'<div class="media-grid">{"".join(media_items)}</div>'
        if idx in videos_by_page:
            video_items = []
            for path in videos_by_page[idx]:
                video_items.append(f'<video controls preload="metadata" src="{data_uri(path)}"></video>')
            media += f'<div class="media-grid videos">{"".join(video_items)}</div>'
        slides_html.append(
            f'<section class="slide" data-index="{idx}"><div class="eyebrow">{html.escape(section)}</div>'
            f'<div class="counter">{idx:02d} / 30</div><h1>{html.escape(title)}</h1>'
            f'<div class="content-grid">{"".join(blocks)}</div>{media}</section>'
        )
    document = f'''<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>DeepMatrix 30页专家汇报版</title><style>
:root{{--bg:#000;--card:rgba(24,27,35,.84);--line:rgba(255,255,255,.13);--text:#f8f8fa;--muted:#a6aab6;--cyan:#5ac8fa;--green:#30d158}}
*{{box-sizing:border-box}} body{{margin:0;background:#000;color:var(--text);font-family:"Microsoft YaHei",system-ui,sans-serif;overflow:hidden}}
canvas{{position:fixed;inset:0;z-index:0}} .slide{{display:none;position:relative;z-index:1;width:100vw;height:100vh;padding:5.5vh 6vw 8vh;background:radial-gradient(circle at 88% 8%,rgba(30,124,240,.17),transparent 28%)}}
.slide.active{{display:block}} .eyebrow{{font:700 1.1vw Arial;color:var(--cyan);letter-spacing:.13em;text-transform:uppercase}} .counter{{position:absolute;right:5vw;top:5.4vh;color:#7f8491;font-size:1vw}}
h1{{font-size:2.45vw;line-height:1.16;margin:.75vh 0 3vh;max-width:86vw}} .content-grid{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:1.1vw;align-content:start}}
.card{{min-height:16vh;padding:1.05vw 1.15vw;border:1px solid var(--line);border-radius:1.35vw;background:var(--card);backdrop-filter:blur(14px)}}
.card h3{{margin:0 0 .75vh;font-size:1.08vw;line-height:1.35;color:#fff}} .card p{{margin:0;color:var(--muted);font-size:.84vw;line-height:1.6}}
.media-grid{{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:1vw;margin-top:1.2vw}} .media-grid img,.media-grid video{{width:100%;height:20vh;object-fit:contain;border-radius:1vw;border:1px solid var(--line);background:#121216}}
.media-grid.videos{{grid-template-columns:repeat(2,minmax(0,1fr))}} .media-grid.videos video{{height:42vh}}
.nav{{position:fixed;z-index:3;left:50%;bottom:2vh;transform:translateX(-50%);display:flex;gap:.6rem;padding:.45rem .7rem;border-radius:2rem;border:1px solid var(--line);background:rgba(18,18,22,.8);backdrop-filter:blur(16px)}}
button{{border:0;border-radius:1.4rem;background:#232731;color:#fff;padding:.55rem .85rem;cursor:pointer}} button:hover{{background:#2e3543}} @media(max-width:900px){{.content-grid{{grid-template-columns:1fr 1fr}}.card h3{{font-size:2vw}}.card p{{font-size:1.5vw}}}}
</style></head><body><canvas id="particles"></canvas>{''.join(slides_html)}
<div class="nav"><button id="prev">←</button><button id="next">→</button><button id="full">全屏</button></div>
<script>
const slides=[...document.querySelectorAll('.slide')];let i=0;function show(n){{i=(n+slides.length)%slides.length;slides.forEach((s,k)=>s.classList.toggle('active',k===i))}}show(0);
document.getElementById('prev').onclick=()=>show(i-1);document.getElementById('next').onclick=()=>show(i+1);document.getElementById('full').onclick=()=>document.documentElement.requestFullscreen();
addEventListener('keydown',e=>{{if(['ArrowRight','PageDown',' '].includes(e.key))show(i+1);if(['ArrowLeft','PageUp'].includes(e.key))show(i-1);if(e.key==='Home')show(0);if(e.key==='End')show(slides.length-1)}});
const c=document.getElementById('particles'),x=c.getContext('2d');let dots=[];function resize(){{c.width=innerWidth;c.height=innerHeight;dots=Array.from({{length:55}},()=>({{x:Math.random()*c.width,y:Math.random()*c.height,r:Math.random()*1.6+.4,v:Math.random()*.18+.04}}))}}function draw(){{x.clearRect(0,0,c.width,c.height);x.fillStyle='rgba(90,200,250,.32)';for(const d of dots){{d.y-=d.v;if(d.y<0)d.y=c.height;x.beginPath();x.arc(d.x,d.y,d.r,0,Math.PI*2);x.fill()}}requestAnimationFrame(draw)}}addEventListener('resize',resize);resize();draw();
</script></body></html>'''
    OUTPUT_HTML.write_text(document, encoding="utf-8")


def build():
    OUT.mkdir(parents=True, exist_ok=True)
    notes = parse_speaker_notes(SPEECH_MD)
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]
    prs.core_properties.title = "DeepMatrix 30页专家汇报版"
    prs.core_properties.subject = "常驻式水下无人作业体系"
    prs.core_properties.author = "深海智人 SEALIEN ROBOTICS"
    prs.core_properties.comments = "2026.07.21 专家汇报修订版；能力状态需以现场核验材料为准。"

    cover = GEN / "deepmatrix_subsea_cover_clean_20260721.png"
    force = GEN / "force_vs_rigid_control_demo_1784540488889.jpg"
    soft1 = SOFT / "897c37333025ca73dc91c8bb79ab93d2.jpg"
    soft2 = SOFT / "cdd010c1bca3873a17cc70a9f3b3cf72.jpg"
    soft3 = SOFT / "2fe894cba886da2a6bf521dcdd26216d.jpg"
    soft4 = SOFT / "7d7b224f059d7c7e383b418e4935aef3.jpg"
    auv = ROBOT / "AUV.png"
    phoenix = ROBOT / "凤凰座.png"
    work_rov = ROBOT / "工作级ROV.png"
    observe_rov = ROBOT / "观察级ROV.png"

    meta = {}

    def new_slide(page, title, section, accent=CYAN, chrome=True):
        slide = prs.slides.add_slide(blank)
        if chrome:
            add_chrome(prs, slide, title, section, page, accent)
        else:
            bg = slide.background.fill
            bg.solid(); bg.fore_color.rgb = BG
        meta[page] = (title, section)
        add_notes(slide, notes.get(page, ""))
        return slide

    # 01 Cover
    title = "DeepMatrix 常驻水下无人作业体系"
    s = new_slide(1, title, "DeepMatrix SYSTEM", CYAN, False)
    card(s, 6.05, 0.55, 6.55, 6.35, fill=CARD_ALT, border=CYAN)
    add_picture_contain(s, phoenix, 6.35, 1.05, 5.95, 4.65)
    text_box(s, "海床作业装备低矮宽体布局参照", 6.45, 5.75, 5.75, 0.35, 14, WHITE, True, PP_ALIGN.CENTER)
    text_box(s, "构型参照 · 非海底对接站实物", 6.45, 6.18, 5.75, 0.3, 11, AMBER, True, PP_ALIGN.CENTER)
    veil = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(5.9), Inches(7.5))
    veil.fill.solid(); veil.fill.fore_color.rgb = BG; veil.line.fill.background()
    text_box(s, "DeepMatrix SYSTEM", 0.78, 0.78, 4.7, 0.32, 10, CYAN, True)
    text_box(s, "DeepMatrix\n常驻水下无人作业体系", 0.75, 1.35, 5.5, 1.85, 31, WHITE, True)
    text_box(s, "从单机替代，走向体系赋能", 0.78, 3.48, 4.9, 0.5, 18, SILVER)
    for i, tag in enumerate(["水下现场无人", "岸基人员监管", "关键节点审批", "风险可控"]):
        pill(s, tag, 0.78 + (i % 2) * 1.75, 4.38 + (i // 2) * 0.54, 1.55, GREEN if i % 2 == 0 else CYAN)
    text_box(s, "深海智人 SEALIEN ROBOTICS  ·  专家汇报版  ·  2026.07", 0.78, 6.72, 5.2, 0.28, 9, MUTED)
    text_box(s, "01 / 30", 11.9, 7.02, 0.7, 0.22, 8, MUTED, True, PP_ALIGN.RIGHT)

    # 02
    title = "高依赖、高成本、高风险：传统水下作业的模式困局"
    s = new_slide(2, title, "PART 1 · INDUSTRY BOTTLENECK", RED)
    add_bento_grid(s, [
        dict(label="01 · COST", title="高额船时成本", body="作业船、燃料、人员轮班与设备动员共同构成高成本链条。", accent=RED),
        dict(label="02 · PEOPLE", title="现场组织负担", body="领航员与甲板团队长时间协同，注意力与轮班压力持续累积。", accent=AMBER),
        dict(label="03 · WINDOW", title="海况窗口约束", body="出航、布放和回收受天气影响，异常响应容易从任务变成资源等待。", accent=CYAN),
    ], cols=3, y=1.78, h=4.55)
    add_section_band(s, "结构性问题：部署链条长、资源组织重、响应不连续", 6.45, RED)

    # 03
    title = "从深远海油气到新能源：水下常驻作业的四大现实需求"
    s = new_slide(3, title, "PART 1 · DEMAND LANDSCAPE", CYAN)
    add_bento_grid(s, [
        dict(label="OIL & GAS", title="深远海油气", body="采油树、防喷器与海底生产系统的周期巡检、状态确认和异常处置。", accent=AMBER),
        dict(label="OFFSHORE WIND", title="海上风电", body="导管架、基础连接与海缆状态的长期监测和近场复核。", accent=GREEN),
        dict(label="SUBSEA NETWORK", title="海底管网", body="长距离扫测、疑似异常定位、复核与资产履历管理。", accent=CYAN),
        dict(label="CRITICAL ASSET", title="关键海事设施", body="长期状态感知、风险分级与应急响应能力。", accent=PURPLE),
    ], cols=2, y=1.55, h=5.25)

    # 04
    title = "双轮驱动：DeepMatrix 体系的经济价值与安全效应"
    s = new_slide(4, title, "PART 1 · VALUE MECHANISM", GREEN)
    add_bento_grid(s, [
        dict(label="VALUE 01", title="减少重复部署", body="重点区域提前驻留，降低每次任务重新动员与布放的组织成本。", accent=GREEN),
        dict(label="VALUE 02", title="分级调用资源", body="巡检、复核和工程干预使用不同装备，避免所有任务调用最高成本资源。", accent=CYAN),
        dict(label="VALUE 03", title="强化安全审计", body="关键节点审批、状态监控与异常退出，让工程动作有边界、有记录。", accent=AMBER),
    ], cols=3, y=1.7, h=4.65)
    add_section_band(s, "所有百分比必须标注：基准工况 · 数据来源 · 实测值 / 测算值 / 目标值", 6.45, GREEN)

    # 05
    title = "单机自动化解决了局部动作，却没有解决连续作业"
    s = new_slide(5, title, "PART 1 · SYSTEM GAP", CYAN)
    add_bento_grid(s, [
        dict(label="SINGLE ROBOT", title="局部动作已经进步", body="路径跟踪、定点悬停、目标识别与机械臂操作持续提升。", accent=GREEN),
        dict(label="GAP 01", title="跨装备协同", body="AUV 发现异常后，如何选择并调度合适的 ROV？", accent=RED),
        dict(label="GAP 02", title="跨任务联动", body="巡检、复核、处置、复检之间缺少统一任务状态。", accent=AMBER),
        dict(label="GAP 03", title="跨周期复用", body="历史日志没有转化为下一次任务可检索、可核验的依据。", accent=PURPLE),
    ], cols=2, y=1.55, h=5.25)

    # 06
    title = "常驻式水下无人作业面临六类系统性约束"
    s = new_slide(6, title, "PART 1 · SYSTEM CONSTRAINTS", CYAN)
    add_bento_grid(s, [
        dict(label="C1", title="能源补给", body="停靠、补能、能量预算", accent=GREEN),
        dict(label="C2", title="弱通信", body="低带宽、高时延、间歇链路", accent=CYAN),
        dict(label="C3", title="异构协同", body="能力、接口、安全规则不同", accent=PURPLE),
        dict(label="C4", title="环境不确定性", body="浑浊、海流、泥沙与遮挡", accent=AMBER),
        dict(label="C5", title="异常处置", body="检测、隔离、降级与回收", accent=RED),
        dict(label="C6", title="知识沉淀", body="质量、版本、权限与溯源", accent=BLUE),
    ], cols=3, y=1.55, h=5.25)

    # 07
    title = "常驻式无人作业新范式：人定义目标，系统组织作业"
    s = new_slide(7, title, "PART 1 · PARADIGM SHIFT", GREEN)
    add_flow(s, [
        dict(label="HUMAN", title="定义目标与边界", body="任务范围\n安全规则\n关键审批", accent=GREEN),
        dict(label="SYSTEM", title="组织任务与资源", body="意图澄清\n约束检查\n异构调度", accent=CYAN),
        dict(label="CONTROL", title="确定性执行", body="导航控制\n姿态控制\n机械臂控制", accent=PURPLE),
    ], y=1.85, h=3.95, accent=GREEN)
    add_section_band(s, "大模型不直接向推进器或机械臂下发底层控制量", 6.25, GREEN)

    # 08
    title = "DeepMatrix 体系：常驻基础设施、硬件矩阵与任务智能"
    s = new_slide(8, title, "PART 2 · SYSTEM DEFINITION", CYAN)
    add_flow(s, [
        dict(label="FOUNDATION", title="定点作业区常驻基础设施", body="停靠 · 补能\n通信 · 边缘计算", accent=BLUE),
        dict(label="ROBOTICS", title="水下机器人硬件矩阵", body="巡检 · 观察\n工程干预", accent=AMBER),
        dict(label="SEAGENT", title="软件任务智能", body="理解 · 组织\n调度 · 知识回溯", accent=GREEN),
    ], y=1.85, h=3.9, accent=CYAN)
    add_section_band(s, "DeepMatrix = 总体体系   ·   水下机器人矩阵 = 执行资源   ·   SEAgent = 任务智能层", 6.25, CYAN)

    # 09
    title = "DeepMatrix 三层总体架构与职责分工"
    s = new_slide(9, title, "PART 2 · THREE-LAYER ARCHITECTURE", CYAN)
    layers = [
        ("L3 · 智能任务与认知层", "意图澄清 · 任务草案 · 知识检索 · 方案解释", GREEN),
        ("L2 · 环境理解与任务分配层", "状态建模 · 约束求解 · 冲突检查 · 安全准入", CYAN),
        ("L1 · 定点作业区常驻执行端", "水下机器人 · 海底对接站 · 边缘计算 · 确定性控制", AMBER),
    ]
    for i, (head, body, color) in enumerate(layers):
        y = 1.62 + i * 1.65
        card(s, 0.72, y, 11.9, 1.38, fill=CARD_ALT if i == 1 else CARD, border=color)
        text_box(s, head, 1.0, y + 0.23, 3.4, 0.38, 15, color, True)
        text_box(s, body, 4.25, y + 0.25, 7.9, 0.55, 12, SILVER)
        pill(s, "责任边界清晰", 10.85, y + 0.86, 1.3, color)

    # 10
    title = "定点作业区常驻执行端：为长期作业而生"
    s = new_slide(10, title, "PART 2 · RESIDENT SUBSEA OPERATIONS AREA", AMBER)
    card(s, 0.72, 1.55, 5.35, 5.25, fill=CARD_ALT, border=AMBER)
    add_picture_contain(s, phoenix, 0.9, 1.83, 5.0, 3.8)
    text_box(s, "海床作业装备构型参照 · 非对接站实物", 1.05, 5.73, 4.7, 0.45, 13, WHITE, True, PP_ALIGN.CENTER)
    pill(s, "构型参照", 2.65, 6.25, 1.5, AMBER)
    add_bento_grid(s, [
        dict(label="ZONE", title="预定义作业区", body="资产范围、安全航路、禁入区与退出路径。", accent=AMBER),
        dict(label="DOCK", title="停靠与补能", body="导向、锁止、连接状态与能量预算。", accent=GREEN),
        dict(label="EDGE", title="通信与边缘", body="事件摘要回传、本地健康监测与安全判断。", accent=CYAN),
        dict(label="STATUS", title="分阶段验证", body="已验证、在研与规划能力逐项标注。", accent=PURPLE),
    ], cols=2, x=6.25, y=1.55, w=6.37, h=5.25, gap=0.18)

    # 11
    title = "上层核心机制：自然语言交互到资源调配的安全闭环"
    s = new_slide(11, title, "PART 2 · SAFE TASK CLOSED LOOP", GREEN)
    add_bento_grid(s, [
        dict(label="01", title="自然语言输入", body="识别资产、范围、时限与风险等级。", accent=CYAN),
        dict(label="02", title="意图澄清", body="缺失关键条件时主动反问，不自行补全。", accent=CYAN),
        dict(label="03", title="任务草案", body="检索履历，生成可解释的候选任务图。", accent=BLUE),
        dict(label="04", title="安全约束校验", body="禁入区、能源、工具、通信与健康状态。", accent=AMBER),
        dict(label="05", title="人工审批", body="接触、旋拧与切割等高风险动作设置审批门。", accent=RED),
        dict(label="06", title="调度与控制", body="调度器分配装备，确定性控制器执行动作。", accent=GREEN),
        dict(label="07", title="监控与归因", body="异常可暂停、可退出、可重规划、可追溯。", accent=PURPLE),
        dict(label="BOUNDARY", title="控制边界", body="大模型不直接控制推进器或机械臂。", accent=GREEN, fill=RGBColor(8, 28, 19)),
    ], cols=4, y=1.5, h=5.35, gap=0.15)

    # 12
    title = "闭环演进：历史作业数据沉淀与知识回溯能力"
    s = new_slide(12, title, "PART 2 · KNOWLEDGE TRACEBACK", CYAN)
    card(s, 0.72, 1.55, 4.55, 5.25, fill=CARD_ALT, border=CYAN)
    add_picture_cover(s, soft2, 0.9, 1.75, 4.2, 2.45)
    text_box(s, "真实界面/历史模块截图", 1.05, 4.45, 3.9, 0.35, 13, WHITE, True, PP_ALIGN.CENTER)
    text_box(s, "截图用于证明已有系统界面；具体能力仍以测试记录为准。", 1.05, 4.95, 3.9, 0.8, 10.5, SILVER, False, PP_ALIGN.CENTER)
    add_bento_grid(s, [
        dict(label="INGEST", title="多模态数据", body="声呐、视频、位姿、力/力矩与报警。", accent=CYAN),
        dict(label="QUALITY", title="质量与审核", body="质量检查、敏感处理、人工确认。", accent=AMBER),
        dict(label="ASSET", title="资产履历", body="按资产、任务、时间和版本结构化关联。", accent=GREEN),
        dict(label="REUSE", title="受控复用", body="历史比对、策略检索与故障原因参考。", accent=PURPLE),
    ], cols=2, x=5.45, y=1.55, w=7.17, h=5.25, gap=0.18)

    # 13
    title = "水下机器人硬件矩阵：公开参考参数与能力边界"
    s = new_slide(13, title, "PART 3 · SUBSEA ROBOTICS", AMBER)
    add_bento_grid(s, [
        dict(label="AUV · NAME TBD", title="巡检 AUV", body="广域巡检与管线扫测\n型号与参数待确认", accent=CYAN, image=auv, badge="待确认"),
        dict(label="INSPECTION ROV", title="观察级 ROV", body="600 msw · ≥16 kg 载荷\n160 kg · 5-DOF 机械臂", accent=GREEN, image=observe_rov),
        dict(label="WORK-CLASS ROV", title="工作级 ROV", body="4000 msw（可选 6000）\n250 hp · 350 kg 载荷\n>12 路液压工具接口", accent=AMBER, image=work_rov),
        dict(label="PHOENIX 600", title="ROV 挖沟机", body="额定 3000 m\n海缆安装、埋设与海床干预", accent=PURPLE, image=phoenix),
    ], cols=4, y=1.5, h=4.95, gap=0.16)
    add_section_band(s, "公开参数来源：Sealien 官网｜采集 2026-07-21｜最终配置以技术协议与测试记录为准", 6.57, AMBER)

    # 14
    title = "能力互补：覆盖扫测、复核、工程干预与复检"
    s = new_slide(14, title, "PART 3 · END-TO-END TASK CHAIN", GREEN)
    add_flow(s, [
        dict(label="STEP 1", title="广域扫测", body="巡检 AUV\n低成本覆盖长距离", accent=CYAN),
        dict(label="STEP 2", title="近场复核", body="观察级 ROV\n识别真实缺陷或误报", accent=GREEN),
        dict(label="STEP 3", title="工程干预", body="工作级 ROV\n按审批调用工具", accent=AMBER),
        dict(label="STEP 4", title="复检归档", body="观察级 ROV / AUV\n结果写入资产履历", accent=PURPLE),
    ], y=1.85, h=4.15, accent=GREEN)
    add_section_band(s, "异构协同 ≠ 多台机器同时下水；而是合适的装备在合适的时间完成合适的任务", 6.33, GREEN)

    # 15
    title = "定点作业区基础设施"
    s = new_slide(15, title, "PART 3 · RESIDENT INFRASTRUCTURE", CYAN)
    add_bento_grid(s, [
        dict(label="DOCKING", title="可靠停靠", body="导向、锁止、防泥沙与连接状态检测。", accent=AMBER, badge="在研"),
        dict(label="ENERGY", title="非接触式补能", body="按装备形态选择并验证水下补能接口。", accent=GREEN, badge="在研"),
        dict(label="COMMS", title="弱水声中继", body="优先传输任务、状态和压缩事件摘要。", accent=CYAN, badge="在研"),
        dict(label="EDGE", title="边缘计算", body="本地识别、健康监测与安全判断。", accent=PURPLE, badge="规划"),
    ], cols=2, y=1.55, h=5.25)
    add_section_band(s, "DeepMatrix 在研/规划基础设施 · 非 Phoenix 600 现有产品参数", 6.57, CYAN)

    # 16
    title = "01. 海洋工程领域知识增强的自然语言交互系统"
    s = new_slide(16, title, "PART 4 · SEAGENT MODULE 01", CYAN)
    card(s, 7.3, 1.55, 5.32, 5.25, fill=CARD_ALT, border=CYAN)
    add_picture_cover(s, soft3, 7.48, 1.75, 4.96, 3.2)
    text_box(s, "真实系统界面", 7.65, 5.22, 4.6, 0.4, 14, WHITE, True, PP_ALIGN.CENTER)
    pill(s, "以现场演示为准", 9.15, 5.84, 1.65, CYAN)
    add_bento_grid(s, [
        dict(label="UNDERSTAND", title="识别专业对象", body="资产编号、任务范围、动作类型与风险等级。", accent=CYAN),
        dict(label="CLARIFY", title="主动反问", body="缺少关键参数时，不允许模糊指令进入执行链。", accent=AMBER),
        dict(label="STRUCTURE", title="结构化任务", body="确认后的语言转为可校验、可审计的任务对象。", accent=GREEN),
    ], cols=1, x=0.72, y=1.55, w=6.4, h=5.25, gap=0.16)

    # 17
    title = "02. 世界模型与环境认知：状态预测与辅助准入"
    s = new_slide(17, title, "PART 4 · SEAGENT MODULE 02", GREEN)
    add_flow(s, [
        dict(label="SENSE", title="多模态融合", body="视觉 · 声呐\n惯导 · 深度\n机器人状态", accent=CYAN),
        dict(label="PREDICT", title="动作影响预测", body="推进器尾流\n工具接触\n泥沙遮挡", accent=PURPLE),
        dict(label="GATE", title="辅助准入", body="风险区 · 置信度\n低置信度主动降级", accent=GREEN),
    ], y=1.9, h=3.9, accent=GREEN)
    add_section_band(s, "世界模型提供辅助判断，不对未来作绝对保证", 6.25, GREEN)

    # 18
    title = "03. 面向集群的多机器人任务分配与人工调配逻辑"
    s = new_slide(18, title, "PART 4 · SEAGENT MODULE 03", CYAN)
    add_bento_grid(s, [
        dict(label="RESOURCE", title="装备能力模型", body="电量、位置、航程、传感器、工具、健康状态。", accent=CYAN),
        dict(label="TASK GRAPH", title="任务依赖图", body="扫测 → 复核 → 审批 → 处置 → 复检。", accent=PURPLE),
        dict(label="METHOD", title="候选方案生成", body="MILP 处理约束优化；MAPPO 用于适用场景的学习型策略。", accent=GREEN),
        dict(label="CHECK", title="冲突与安全检查", body="时空冲突、能源余量、通信窗口与安全规则。", accent=AMBER),
        dict(label="HUMAN", title="人工调配入口", body="锁定装备、调整优先级、撤销任务、完整审计。", accent=RED),
        dict(label="EVIDENCE", title="指标需基准测试", body="求解时间、成功率与最优性仅引用统一算例结果。", accent=BLUE),
    ], cols=3, y=1.55, h=5.25)

    # 19
    title = "04. 基于对象特性的智能控制策略：柔性、刚性与阀门操作"
    s = new_slide(19, title, "PART 4 · SEAGENT MODULE 04", GREEN)
    add_bento_grid(s, [
        dict(label="SOFT", title="柔性对象", body="海星或软质缆线\n低刚度顺应力控制\n限制接触力", accent=GREEN),
        dict(label="RIGID", title="刚性构件", body="石块或刚性物体\n位置—力混合控制\n设置夹持力上限", accent=CYAN),
        dict(label="VALVE", title="金属阀门", body="轴线识别与工具对准\n扭矩控制\n过载保护与停止条件", accent=AMBER),
    ], cols=3, y=1.55, h=3.0)
    card(s, 0.72, 4.75, 11.9, 2.05, fill=CARD_ALT, border=GREEN)
    pic = add_picture_cover(s, force, 0.9, 4.92, 4.2, 1.7)
    pic.crop_top = 0.20
    text_box(s, "对象特性决定控制目标", 5.45, 5.12, 5.8, 0.48, 19, WHITE, True)
    text_box(s, "不是简单在“柔”和“硬”之间切换，而是按对象、任务与安全规则选择控制参数。", 5.45, 5.72, 6.3, 0.62, 11, SILVER)

    # 20
    title = "05. 子任务流程管理：全节点观测、校验与保护"
    s = new_slide(20, title, "PART 4 · SEAGENT MODULE 05", CYAN)
    add_flow(s, [
        dict(label="01", title="资产识别", body="对象一致", accent=CYAN),
        dict(label="02", title="环境勘察", body="空间可达", accent=CYAN),
        dict(label="03", title="工具匹配", body="能力适配", accent=PURPLE),
        dict(label="04", title="姿态对准", body="误差受控", accent=AMBER),
        dict(label="05", title="人工审批", body="高风险门", accent=RED),
        dict(label="06", title="执行监控", body="阈值停止", accent=GREEN),
        dict(label="07", title="复检归档", body="结果闭环", accent=BLUE),
    ], y=2.0, h=3.4, accent=CYAN)
    add_section_band(s, "每个节点都有前置条件、通过阈值、超时规则和失败出口", 6.05, CYAN)

    # 21
    title = "06. 异常处理与降级机制：推进器与通信故障拆解"
    s = new_slide(21, title, "PART 4 · SEAGENT MODULE 06", RED)
    add_bento_grid(s, [
        dict(label="FAULT A · DETECT", title="推进器异常检测", body="转速、指令和电流关系异常。", accent=RED),
        dict(label="FAULT A · ISOLATE", title="故障隔离", body="剩余推力重分配，中止当前任务。", accent=AMBER),
        dict(label="FAULT A · SAFE", title="按机型进入安全模式", body="返航、安全保持、应急装置或人工回收。", accent=GREEN),
        dict(label="FAULT B · LOSS", title="通信失联确认", body="链路超时、状态冻结与风险分级。", accent=RED),
        dict(label="AUV POLICY", title="AUV 失联策略", body="等待、返航或按预案应急上浮。", accent=CYAN),
        dict(label="ROV POLICY", title="ROV 失联策略", body="结合缆控状态、剩余推力和甲板回收流程。", accent=PURPLE),
    ], cols=3, y=1.55, h=5.25)

    # 22
    title = "07. 水下资产与海事知识库：系统的知识底座"
    s = new_slide(22, title, "PART 4 · SEAGENT MODULE 07", GREEN)
    add_bento_grid(s, [
        dict(label="ASSET", title="水下资产数据", body="型号、三维结构、维修历史与风险等级。", accent=CYAN),
        dict(label="ROBOT", title="机器人能力数据", body="载荷、工具、动力、接口与安全限制。", accent=AMBER),
        dict(label="ENVIRONMENT", title="环境与水文数据", body="海流、地形、能见度和历史状态。", accent=BLUE),
        dict(label="RULES", title="规程与专家案例", body="审批要求、作业规则和故障处置经验。", accent=GREEN),
    ], cols=2, y=1.55, h=4.55)
    add_section_band(s, "知识必须具备：来源 · 版本 · 权限 · 有效期 · 引用记录", 6.36, GREEN)

    # 23
    title = "场景闭环（1）：周期任务下发与定点作业区机器人按需唤醒"
    s = new_slide(23, title, "PART 5 · SCENARIO 01", CYAN)
    card(s, 8.7, 1.55, 3.92, 5.25, fill=CARD_ALT, border=CYAN)
    add_picture_contain(s, auv, 8.9, 1.85, 3.5, 3.4)
    text_box(s, "巡检 AUV", 9.0, 5.45, 3.3, 0.42, 16, WHITE, True, PP_ALIGN.CENTER)
    pill(s, "按需唤醒", 10.0, 6.0, 1.3, GREEN)
    add_bento_grid(s, [
        dict(label="PLAN", title="读取周期计划", body="核对资产范围、历史履历和安全边界。", accent=CYAN),
        dict(label="CHECK", title="检查装备状态", body="电量、传感器、航线与通信窗口。", accent=AMBER),
        dict(label="LAUNCH", title="审批后启航", body="沿导向滑轨驶离，进入预设巡检走廊。", accent=GREEN),
        dict(label="COMMS", title="弱链路回传", body="只回传位置、健康状态和必要摘要。", accent=PURPLE),
    ], cols=2, x=0.72, y=1.55, w=7.8, h=5.25)

    # 24
    title = "场景闭环（2）：异常识别、风险评估与作业重规划"
    s = new_slide(24, title, "PART 5 · SCENARIO 02", RED)
    add_flow(s, [
        dict(label="EDGE", title="边缘识别", body="发现疑似气泡羽流\n生成置信度", accent=RED),
        dict(label="SUMMARY", title="压缩事件摘要", body="位置 · 时间\n关键特征", accent=CYAN),
        dict(label="REASON", title="风险评估", body="调用资产履历\n判断证据充分性", accent=AMBER),
        dict(label="REPLAN", title="审批后重规划", body="优先复核\n再决定是否处置", accent=GREEN),
    ], y=1.85, h=4.15, accent=RED)
    add_section_band(s, "原始大体量数据留待链路条件允许时同步", 6.32, RED)

    # 25
    title = "场景闭环（3）：多机协同工程干预、复检与履历入库"
    s = new_slide(25, title, "PART 5 · SCENARIO 03", GREEN)
    add_flow(s, [
        dict(label="ALIGN", title="识别与对准", body="目标确认\n工具匹配\n轴线对准", accent=CYAN),
        dict(label="APPROVE", title="安全审批", body="通信 · 姿态\n扭矩上限\n退出路径", accent=RED),
        dict(label="ACT", title="确定性执行", body="旋紧或关闭阀门\n阈值触发停止", accent=AMBER),
        dict(label="VERIFY", title="复检与归档", body="影像 · 力矩曲线\n审批记录 · 资产履历", accent=GREEN),
    ], y=1.85, h=4.15, accent=GREEN)
    add_section_band(s, "边界明确 · 过程可审计 · 异常可退出", 6.32, GREEN)

    # 26
    title = "实测验证：水池与现场测试视频展示"
    s = new_slide(26, title, "PART 5 · VALIDATION EVIDENCE", CYAN)
    card(s, 0.72, 1.55, 5.85, 5.25, fill=CARD_ALT, border=CYAN)
    card(s, 6.77, 1.55, 5.85, 5.25, fill=CARD_ALT, border=GREEN)
    text_box(s, "SEAgent 1.0 闭环测试", 0.95, 1.8, 5.35, 0.4, 15, CYAN, True)
    add_movie_or_link(s, SEAGENT / "demo.mp4", soft3, 0.95, 2.32, 5.35, 3.0)
    text_box(s, "请核对：日期 · 环境 · 任务 · 指标 · 结果边界", 0.98, 5.57, 5.25, 0.55, 10.5, SILVER, False, PP_ALIGN.CENTER)
    text_box(s, "水下机器人装备动画/展示", 7.0, 1.8, 5.35, 0.4, 15, GREEN, True)
    add_movie_or_link(s, VIDEO / "凤凰座动画视频.mp4", phoenix, 7.0, 2.32, 5.35, 3.0)
    text_box(s, "动画用于结构展示，不等同于海试证据", 7.02, 5.57, 5.25, 0.55, 10.5, SILVER, False, PP_ALIGN.CENTER)
    pill(s, "以测试记录为准", 5.76, 6.35, 1.8, AMBER)

    # 27
    title = "工程路线：从数字孪生、样机测试到商业常驻"
    s = new_slide(27, title, "PART 5 · ENGINEERING ROADMAP", GREEN)
    add_flow(s, [
        dict(label="STAGE 1", title="数字孪生", body="任务流程\n异常分支", accent=GREEN, badge="待核验"),
        dict(label="STAGE 2", title="单机接口", body="语言任务\n控制闭环", accent=GREEN, badge="待核验"),
        dict(label="STAGE 3", title="定点作业区闭环", body="停靠补能\n多机协同", accent=CYAN, badge="在研"),
        dict(label="STAGE 4", title="典型海域", body="场景示范\n工程验收", accent=PURPLE, badge="规划"),
        dict(label="STAGE 5", title="商业常驻", body="长期运营\n规模复制", accent=AMBER, badge="目标"),
    ], y=1.83, h=4.25, accent=GREEN)
    add_section_band(s, "每一阶段设置可验收退出条件；状态标签随证据材料更新", 6.4, GREEN)

    # 28
    title = "深海智人：水下机器人研发、测试与知识产权底座"
    s = new_slide(28, title, "PART 5 · ENGINEERING FOUNDATION", CYAN)
    add_bento_grid(s, [
        dict(label="ROBOTICS", title="机器人本体研制", body="机械、电气、推进、控制与系统集成。", accent=CYAN, image=observe_rov),
        dict(label="SOFTWARE", title="软件与任务智能", body="任务编排、调度、知识与测试工具链。", accent=GREEN, image=soft1),
        dict(label="VALIDATION", title="测试与验证设施", body="使用真实水池、实验室与现场素材，注明测试条件。", accent=AMBER, image=phoenix),
        dict(label="IP EVIDENCE", title="知识产权材料", body="按专利与软件著作权分类，注明统计日期与口径。", accent=PURPLE),
    ], cols=4, y=1.5, h=5.35, gap=0.16)

    # 29
    title = "共建生态：开放接口、联合验证与示范应用"
    s = new_slide(29, title, "PART 5 · OPEN COLLABORATION", GREEN)
    add_bento_grid(s, [
        dict(label="CO-CREATE", title="真实场景联合验证", body="与油气、风电和海事业主共同定义基准数据与验收指标。", accent=GREEN),
        dict(label="RESEARCH", title="关键技术联合研发", body="弱通信、多机调度、世界模型与异常降级。", accent=CYAN),
        dict(label="STANDARD", title="安全接口与标准", body="任务、数据与能力接口经过权限管理和安全校验。", accent=PURPLE),
    ], cols=3, y=1.75, h=4.5)
    add_section_band(s, "合作起点：选择一个高价值、边界清晰、可验收的示范场景", 6.42, GREEN)

    # 30
    title = "智慧深海，赋能未来：共同开启海底无人作业新阶段"
    s = new_slide(30, title, "DeepMatrix · CLOSING", CYAN, False)
    add_picture_cover(s, cover, 6.2, 0, 7.133, 7.5)
    text_box(s, "智慧深海，赋能未来", 0.82, 0.82, 4.9, 0.35, 11, CYAN, True)
    text_box(s, "DeepMatrix 要升级的，\n是海底作业的\n组织方式", 0.78, 1.55, 5.45, 2.2, 29, WHITE, True, PP_ALIGN.LEFT, MSO_ANCHOR.MIDDLE)
    text_box(s, "真实数据 · 分阶段验证 · 开放合作", 0.82, 4.15, 5.15, 0.5, 16, GREEN, True)
    text_box(s, "长期驻留   ·   异构协同\n少人干预   ·   风险可控", 0.82, 5.08, 4.9, 0.75, 12.5, SILVER)
    text_box(s, "深海智人 SEALIEN ROBOTICS\nwww.sealien.net  ·  谢谢", 0.82, 6.42, 4.9, 0.5, 9.5, WHITE, True)
    text_box(s, "30 / 30", 11.8, 7.02, 0.75, 0.2, 8, MUTED, True, PP_ALIGN.RIGHT)

    prs.save(OUTPUT_PPTX)
    images_by_page = {
        1: [cover], 10: [phoenix], 12: [soft2],
        13: [auv, observe_rov, work_rov, phoenix], 16: [soft3],
        19: [force], 23: [auv], 28: [observe_rov, phoenix], 30: [cover],
    }
    videos_by_page = {26: [SEAGENT / "demo.mp4", VIDEO / "凤凰座动画视频.mp4"]}
    build_html(prs, meta, images_by_page, videos_by_page)
    print(f"PPTX: {OUTPUT_PPTX}")
    print(f"HTML: {OUTPUT_HTML}")
    print(f"Slides: {len(prs.slides)}")


if __name__ == "__main__":
    build()
