"""Regenerate docs/style-preview.png from the compiled demo documents.

Usage (from the repository root, after building main.pdf and options.pdf):

    python tests/make_style_preview.py

Requires pdftoppm (poppler) and Pillow. Only the pages listed in SLIDES are
rendered. The page numbers follow the frame order of main.tex / tests/options.tex,
so update SLIDES whenever frames are added to or moved within those files.
"""
from io import BytesIO
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "style-preview.png"

VERSION = "v1.0"
SUBTITLE = ("东华大学学术汇报 Beamer 模板 · 锦缎红 / 晨曦红 / 风帆黄 / 基石灰 · "
            "选项：titlestyle / sectionpage / background / progressbar / numbering / "
            "alignment / covered")

# (source pdf, page number, label, note)
SLIDES = [
    ("main.pdf", 1, "标题页", "标题区让位右上 LOGO"),
    ("main.pdf", 2, "目录页 toc", "红纹样 + 同色系大号节序号（默认）"),
    ("main.pdf", 5, "目录页 panel", "红面板 ： 右侧文字区 = 黄金比"),
    ("main.pdf", 8, "目录页 split", "分栏，当前节下展开小节"),
    ("main.pdf", 3, "内容页 bar", "徽标 / 标题 / 正文共用版心边距"),
    ("main.pdf", 11, "副标题入条", "标题首行位置固定"),
    ("main.pdf", 12, "titlestyle=minimal", "答辩学术风"),
    ("main.pdf", 6, "列表", "按层级分组间距"),
    ("main.pdf", 18, "covered=transparent", "分步显示 · 渐进式披露"),
    ("main.pdf", 20, "块与定理", "0.3cm 内边距的圆角卡片"),
    ("main.pdf", 23, "表格", "书册式 · 中性灰细线"),
    ("main.pdf", 22, "代码高亮", "style=dhucode"),
    ("main.pdf", 21, "数学公式", "公式保持衬线，不随正文黑体"),
    ("options.pdf", 3, "暗色模式", "警示块保持红色，不与示例块撞色"),
    ("main.pdf", 10, "[standout] 全屏大字", "关键结论页，不计页码"),
]

RED, BG, INK, MUTED = (160, 2, 31), (236, 236, 238), (40, 38, 37), (120, 116, 114)
COLS, CELLW, GAP, PAD = 5, 400, 16, 22
CELLH = round(CELLW * 9 / 16)
LABELH, HEADH = 46, 92


def render(pdf, page):
    """Read exactly one PNG from Poppler without a temporary directory."""
    result = subprocess.run(
        ["pdftoppm", "-r", "200", "-f", str(page), "-l", str(page),
         "-singlefile", "-png", str(ROOT / pdf)],
        check=True,
        stdout=subprocess.PIPE,
    )
    with Image.open(BytesIO(result.stdout)) as image:
        return image.convert("RGB")

def font(candidates, size):
    for name in candidates:
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default()


def main():
    cjk = ["msyh.ttc", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]
    cjk_bold = ["msyhbd.ttc"] + cjk
    f_title = font(cjk_bold, 25)
    f_sub = font(cjk, 13)
    f_num = font(cjk_bold, 14)
    f_lab = font(cjk, 13)

    rows = (len(SLIDES) + COLS - 1) // COLS
    width = PAD * 2 + COLS * CELLW + (COLS - 1) * GAP
    height = HEADH + PAD + rows * (CELLH + LABELH + GAP)
    sheet = Image.new("RGB", (width, height), BG)
    draw = ImageDraw.Draw(sheet)
    draw.rectangle([0, 0, width, 5], fill=RED)
    draw.text((PAD, 16), f"RamenBeamer {VERSION} · 样式总览", fill=INK, font=f_title)
    draw.text((PAD + 1, 55), SUBTITLE, fill=MUTED, font=f_sub)

    for i, (pdf, page, title, note) in enumerate(SLIDES):
        im = render(pdf, page)
        im = im.resize((CELLW, CELLH), Image.LANCZOS)
        x = PAD + (i % COLS) * (CELLW + GAP)
        y = HEADH + PAD + (i // COLS) * (CELLH + LABELH + GAP)
        sheet.paste(im, (x, y))
        draw.rectangle([x - 1, y - 1, x + CELLW, y + CELLH], outline=(205, 205, 208))
        draw.text((x, y + CELLH + 9), f"{i + 1:02d}", fill=RED, font=f_num)
        draw.text((x + 26, y + CELLH + 7), title, fill=INK, font=f_lab)
        draw.text((x + 26, y + CELLH + 25), note, fill=MUTED, font=f_lab)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(OUT, optimize=True)
    print(f"{OUT} {sheet.size}")


if __name__ == "__main__":
    main()
