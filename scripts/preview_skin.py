"""64x64 / 128x128 Minecraft スキン PNG から前後左右のプレビュー画像を生成するスクリプト。"""

from __future__ import annotations

import argparse
from pathlib import Path
from PIL import Image, ImageDraw


def _paste_part(
    canvas: Image.Image,
    skin: Image.Image,
    base_box: tuple[int, int, int, int],
    overlay_box: tuple[int, int, int, int] | None,
    dest_xy: tuple[int, int],
    unit: int,
) -> None:
    """ベースレイヤーとオーバーレイを重ねて貼り付ける。unit=1(64x64) or 2(128x128)。"""
    bx, by, bw, bh = [v * unit for v in base_box]
    dx, dy = dest_xy[0] * unit, dest_xy[1] * unit
    part = skin.crop((bx, by, bx + bw, by + bh)).convert("RGBA")
    canvas.alpha_composite(part, (dx, dy))
    if overlay_box is not None:
        ox, oy, ow, oh = [v * unit for v in overlay_box]
        over = skin.crop((ox, oy, ox + ow, oy + oh)).convert("RGBA")
        canvas.alpha_composite(over, (dx, dy))


def render_preview(skin_path: Path, out_path: Path, slim: bool = True, scale: int | None = None) -> None:
    """正面・背面・左側面・右側面を並べたプレビュー画像を生成する。"""
    skin = Image.open(skin_path).convert("RGBA")
    if skin.size == (64, 64):
        unit = 1
        eff_scale = scale if scale is not None else 12
    elif skin.size == (128, 128):
        unit = 2
        eff_scale = scale if scale is not None else 6
    else:
        raise ValueError(f"スキンサイズは 64x64 または 128x128 である必要があります（現在: {skin.size}）")

    arm_w = 3 if slim else 4
    fb_w = arm_w * 2 + 8
    side_w = 8

    gap = 6
    margin = 6
    total_w = margin * 2 + fb_w * 2 + side_w * 2 + gap * 3
    total_h = margin * 2 + 32 + 6

    sheet = Image.new("RGBA", (total_w * unit, total_h * unit), (240, 244, 248, 255))

    def new_view(w: int) -> Image.Image:
        return Image.new("RGBA", (w * unit, 32 * unit), (0, 0, 0, 0))

    # --- 1. Front ---
    front = new_view(fb_w)
    head_x = (fb_w - 8) // 2
    body_x = arm_w
    _paste_part(front, skin, (8, 8, 8, 8), (40, 8, 8, 8), (head_x, 0), unit)
    _paste_part(front, skin, (20, 20, 8, 12), (20, 36, 8, 12), (body_x, 8), unit)
    _paste_part(front, skin, (44, 20, arm_w, 12), (44, 36, arm_w, 12), (0, 8), unit)
    _paste_part(front, skin, (36, 52, arm_w, 12), (52, 52, arm_w, 12), (body_x + 8, 8), unit)
    _paste_part(front, skin, (4, 20, 4, 12), (4, 36, 4, 12), (body_x, 20), unit)
    _paste_part(front, skin, (20, 52, 4, 12), (4, 52, 4, 12), (body_x + 4, 20), unit)

    # --- 2. Back ---
    back = new_view(fb_w)
    ra_back_x = 51 if slim else 52
    la_back_x = 43 if slim else 44
    la_over_back_x = 59 if slim else 60
    _paste_part(back, skin, (24, 8, 8, 8), (56, 8, 8, 8), (head_x, 0), unit)
    _paste_part(back, skin, (32, 20, 8, 12), (32, 36, 8, 12), (body_x, 8), unit)
    _paste_part(back, skin, (la_back_x, 52, arm_w, 12), (la_over_back_x, 52, arm_w, 12), (0, 8), unit)
    _paste_part(back, skin, (ra_back_x, 20, arm_w, 12), (ra_back_x, 36, arm_w, 12), (body_x + 8, 8), unit)
    _paste_part(back, skin, (28, 52, 4, 12), (12, 52, 4, 12), (body_x, 20), unit)
    _paste_part(back, skin, (12, 20, 4, 12), (12, 36, 4, 12), (body_x + 4, 20), unit)

    # --- 3. Right Side ---
    rside = new_view(side_w)
    _paste_part(rside, skin, (0, 8, 8, 8), (32, 8, 8, 8), (0, 0), unit)
    _paste_part(rside, skin, (0, 20, 4, 12), (0, 36, 4, 12), (2, 20), unit)
    _paste_part(rside, skin, (40, 20, 4, 12), (40, 36, 4, 12), (2, 8), unit)

    # --- 4. Left Side ---
    lside = new_view(side_w)
    la_outer_x = 39 if slim else 40
    la_over_outer_x = 55 if slim else 56
    _paste_part(lside, skin, (16, 8, 8, 8), (48, 8, 8, 8), (0, 0), unit)
    _paste_part(lside, skin, (24, 52, 4, 12), (8, 52, 4, 12), (2, 20), unit)
    _paste_part(lside, skin, (la_outer_x, 52, 4, 12), (la_over_outer_x, 52, 4, 12), (2, 8), unit)

    x_front = margin
    x_back = x_front + fb_w + gap
    x_rside = x_back + fb_w + gap
    x_lside = x_rside + side_w + gap

    sheet.alpha_composite(front, (x_front * unit, margin * unit))
    sheet.alpha_composite(back, (x_back * unit, margin * unit))
    sheet.alpha_composite(rside, (x_rside * unit, margin * unit))
    sheet.alpha_composite(lside, (x_lside * unit, margin * unit))

    scaled = sheet.resize(
        (total_w * unit * eff_scale, total_h * unit * eff_scale),
        Image.Resampling.NEAREST,
    )
    draw = ImageDraw.Draw(scaled)
    labels = [
        ("FRONT", x_front),
        ("BACK", x_back),
        ("RIGHT", x_rside),
        ("LEFT", x_lside),
    ]
    for text, lx in labels:
        draw.text(
            (lx * unit * eff_scale, (margin + 33) * unit * eff_scale),
            text,
            fill=(60, 70, 85, 255),
        )

    out_path.parent.mkdir(parents=True, exist_ok=True)
    scaled.save(out_path)
    print(f"Preview saved: {out_path}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Minecraft 64x64/128x128 スキンのプレビュー画像を生成")
    parser.add_argument("skin", type=Path, help="入力スキン PNG パス")
    parser.add_argument("-o", "--output", type=Path, help="出力プレビュー PNG パス")
    parser.add_argument("--classic", action="store_true", help="クラシック腕(4px)として描画")
    parser.add_argument("--scale", type=int, default=None, help="拡大倍率")
    args = parser.parse_args()

    out = args.output or args.skin.parent / "previews" / f"{args.skin.stem}_preview.png"
    render_preview(args.skin, out, slim=not args.classic, scale=args.scale)


if __name__ == "__main__":
    main()
