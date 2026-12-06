"""MI-CHAN (妹) の Minecraft 統合版 128x128 HD スリムスキンを生成するスクリプト。"""

from __future__ import annotations

from pathlib import Path
from PIL import Image


# 共通・肌・髪・表情パレット
SKIN = (248, 214, 188, 255)
SKIN_SHADE = (232, 190, 160, 255)
SKIN_BLUSH_SOFT = (248, 186, 180, 255)
SKIN_BLUSH = (246, 152, 158, 255)

HAIR_BASE = (36, 28, 27, 255)
HAIR_DARK = (22, 16, 16, 255)
HAIR_LIGHT = (68, 53, 49, 255)
HAIR_SHINE = (118, 94, 88, 255)
HAIR_CORNER_HI = (146, 120, 112, 255)

EYE_DARK = (24, 18, 22, 255)
EYE_MID = (56, 40, 44, 255)
EYE_WHITE = (255, 255, 255, 255)
MOUTH_LINE = (158, 86, 82, 255)

# 赤ワンピース版カラー
RED_DRESS = (212, 68, 92, 255)
RED_DRESS_DARK = (178, 48, 72, 255)
RED_DRESS_LIGHT = (228, 96, 118, 255)
RIBBON_DARK = (46, 42, 48, 255)
RIBBON_CHECK = (182, 62, 78, 255)
STRIPE_BLACK = (34, 34, 40, 255)
STRIPE_WHITE = (238, 240, 244, 255)

# ミントスニーカー
MINT_SHOE = (138, 212, 194, 255)
MINT_SHOE_DARK = (104, 178, 162, 255)
SHOE_SOLE = (228, 232, 236, 255)

# 普段着版 (TNT Tシャツ + ピンクドットパンツ)
TEE_GREEN = (72, 158, 76, 255)
TEE_GREEN_DARK = (54, 128, 58, 255)
TNT_RED = (218, 62, 58, 255)
TNT_WHITE = (244, 242, 236, 255)
TNT_BLACK = (36, 36, 40, 255)
CREEPER_GREEN = (104, 212, 92, 255)

PANTS_PINK = (242, 184, 198, 255)
PANTS_PINK_SHADE = (222, 162, 178, 255)
PANTS_DOT = (118, 76, 94, 255)


def fill_rect(img: Image.Image, x: int, y: int, w: int, h: int, color: tuple[int, int, int, int]) -> None:
    for py in range(y, y + h):
        for px in range(x, x + w):
            img.putpixel((px, py), color)


def fill_hair_tex(img: Image.Image, x: int, y: int, w: int, h: int) -> None:
    for py in range(y, y + h):
        for px in range(x, x + w):
            if (px + py * 2) % 9 == 0:
                img.putpixel((px, py), HAIR_DARK)
            elif (px * 3 + py) % 13 == 0:
                img.putpixel((px, py), HAIR_LIGHT)
            else:
                img.putpixel((px, py), HAIR_BASE)


def draw_michan_head_hd(img: Image.Image) -> None:
    """128x128 HD 用：妹ちゃん（MI-CHAN）の丸みボブ＋軽め前髪＋つぶらな瞳を描画。"""
    fill_hair_tex(img, 16, 0, 16, 16)
    fill_rect(img, 32, 0, 16, 16, SKIN_SHADE)
    fill_hair_tex(img, 0, 16, 16, 16)
    fill_hair_tex(img, 32, 16, 16, 16)
    fill_hair_tex(img, 48, 16, 16, 16)

    fill_rect(img, 0, 28, 4, 4, SKIN)
    fill_rect(img, 44, 28, 4, 4, SKIN)

    fx, fy = 16, 16
    fill_rect(img, fx, fy, 16, 16, SKIN)
    fill_rect(img, fx + 2, fy + 4, 12, 2, SKIN_SHADE)

    # 軽めのパッツン前髪（シースルー風ギザギザ）
    fill_hair_tex(img, fx, fy, 16, 3)
    for bx in range(16):
        if bx in (0, 1, 2, 4, 5, 7, 9, 11, 13, 14, 15):
            img.putpixel((fx + bx, fy + 3), HAIR_BASE)
        if bx in (0, 1, 3, 6, 10, 14, 15):
            img.putpixel((fx + bx, fy + 4), HAIR_BASE)
    for bx in (0, 1, 14, 15):
        img.putpixel((fx + bx, fy + 5), HAIR_BASE)

    # ベース層の上角に強めハイライト（丸み表現）
    for face_x in (0, 16, 32, 48):
        img.putpixel((face_x, 16), HAIR_CORNER_HI)
        img.putpixel((face_x + 1, 16), HAIR_SHINE)
        img.putpixel((face_x + 2, 16), HAIR_LIGHT)
        img.putpixel((face_x, 17), HAIR_SHINE)
        img.putpixel((face_x + 1, 17), HAIR_LIGHT)
        img.putpixel((face_x, 18), HAIR_LIGHT)

        img.putpixel((face_x + 15, 16), HAIR_CORNER_HI)
        img.putpixel((face_x + 14, 16), HAIR_SHINE)
        img.putpixel((face_x + 13, 16), HAIR_LIGHT)
        img.putpixel((face_x + 15, 17), HAIR_SHINE)
        img.putpixel((face_x + 14, 17), HAIR_LIGHT)
        img.putpixel((face_x + 15, 18), HAIR_LIGHT)

    # ボブサイド
    fill_rect(img, fx, fy + 5, 2, 11, HAIR_BASE)
    fill_rect(img, fx + 14, fy + 5, 2, 11, HAIR_BASE)
    img.putpixel((fx + 2, fy + 14), HAIR_DARK)
    img.putpixel((fx + 2, fy + 15), HAIR_BASE)
    img.putpixel((fx + 13, fy + 14), HAIR_DARK)
    img.putpixel((fx + 13, fy + 15), HAIR_BASE)

    # つぶらな瞳 (2x3)
    def draw_eye(ex: int, ey: int) -> None:
        fill_rect(img, ex, ey, 2, 2, EYE_DARK)
        fill_rect(img, ex, ey + 2, 2, 1, EYE_MID)
        img.putpixel((ex, ey), EYE_WHITE)

    draw_eye(fx + 4, fy + 8)
    draw_eye(fx + 10, fy + 8)

    # チーク
    for cx in (fx + 2, fx + 12):
        img.putpixel((cx, fy + 11), SKIN_BLUSH)
        img.putpixel((cx + 1, fy + 11), SKIN_BLUSH)
        img.putpixel((cx, fy + 12), SKIN_BLUSH_SOFT)
        img.putpixel((cx + 1, fy + 12), SKIN_BLUSH_SOFT)

    # 笑顔（細い1px U字スマイル）
    img.putpixel((fx + 6, fy + 13), MOUTH_LINE)
    img.putpixel((fx + 9, fy + 13), MOUTH_LINE)
    img.putpixel((fx + 7, fy + 14), MOUTH_LINE)
    img.putpixel((fx + 8, fy + 14), MOUTH_LINE)

    # Hat Overlay: 丸みカット & アーチツヤ
    fill_hair_tex(img, 82, 1, 12, 14)
    fill_hair_tex(img, 81, 2, 14, 12)
    fill_hair_tex(img, 82, 16, 12, 3)
    fill_hair_tex(img, 80, 18, 16, 1)
    for bx in (2, 5, 8, 11, 13):
        img.putpixel((80 + bx, 19), HAIR_DARK)

    fill_hair_tex(img, 66, 16, 8, 16)
    fill_hair_tex(img, 64, 18, 12, 14)
    fill_hair_tex(img, 102, 16, 8, 16)
    fill_hair_tex(img, 100, 18, 12, 14)
    fill_hair_tex(img, 114, 16, 12, 16)
    fill_hair_tex(img, 112, 18, 16, 14)

    for hx, hy in [(84, 17), (85, 17), (86, 16), (87, 16), (88, 16), (89, 16), (90, 17), (91, 17)]:
        img.putpixel((hx, hy), HAIR_SHINE)
    for hx, hy in [(116, 19), (117, 19), (118, 18), (119, 18), (120, 18), (121, 18), (122, 19), (123, 19)]:
        img.putpixel((hx, hy), HAIR_SHINE)


def draw_mint_sneakers(img: Image.Image, base_x: int, base_y: int) -> None:
    """ミントグリーンのスニーカーを描画（y: rel 18..23）。"""
    for py in range(base_y + 18, base_y + 24):
        rel_y = py - base_y
        for px in range(base_x, base_x + 32):
            if rel_y < 22:
                c = MINT_SHOE_DARK if rel_y == 18 else MINT_SHOE
            else:
                c = SHOE_SOLE
            img.putpixel((px, py), c)
    # 靴紐の白アクセント (Front)
    fill_rect(img, base_x + 11, base_y + 19, 2, 2, STRIPE_WHITE)


def draw_back_text_mi(img: Image.Image, fg: tuple[int, int, int, int], shadow: tuple[int, int, int, int], top_y: int = 48) -> None:
    """背中中央 (x=64..79) に 'MI' の文字を描画する (M:5x5, I:3x5)。"""
    # M at x=67..71, I at x=74..76
    pixels = [
        # M
        (67, 0), (71, 0),
        (67, 1), (68, 1), (70, 1), (71, 1),
        (67, 2), (69, 2), (71, 2),
        (67, 3), (71, 3),
        (67, 4), (71, 4),
        # I
        (74, 0), (75, 0), (76, 0),
        (75, 1),
        (75, 2),
        (75, 3),
        (74, 4), (75, 4), (76, 4),
    ]
    for px, dy in pixels:
        img.putpixel((px + 1, top_y + dy + 1), shadow)
    for px, dy in pixels:
        img.putpixel((px, top_y + dy), fg)


def generate_michan_red_hd(out_path: Path) -> None:
    """128x128 HD 赤長袖ワンピース＋黒白ボーダータイツ＋ミントスニーカー版。"""
    img = Image.new("RGBA", (128, 128), (0, 0, 0, 0))
    draw_michan_head_hd(img)

    # TORSO
    fill_rect(img, 40, 32, 16, 8, RED_DRESS)
    fill_rect(img, 56, 32, 16, 8, RED_DRESS_DARK)
    fill_rect(img, 32, 40, 48, 24, RED_DRESS)
    fill_rect(img, 64, 40, 16, 24, RED_DRESS_DARK)
    # 縦リブ風の陰影
    for px in range(40, 56, 3):
        fill_rect(img, px, 42, 1, 22, RED_DRESS_LIGHT)

    # 襟ぐり肌色 & 背中ボブ毛先
    fill_rect(img, 45, 40, 6, 2, SKIN)
    fill_rect(img, 46, 42, 4, 1, SKIN_SHADE)
    fill_hair_tex(img, 66, 40, 12, 3)
    fill_hair_tex(img, 66, 72, 12, 2)

    # 背中に 'MI'
    draw_back_text_mi(img, (255, 255, 255, 255), (140, 32, 54, 255), top_y=48)

    # 胸元のチェックリボン（2つ）
    for rx, ry in [(45, 44), (47, 49)]:
        fill_rect(img, rx, ry, 4, 2, RIBBON_DARK)
        img.putpixel((rx + 1, ry), RIBBON_CHECK)
        img.putpixel((rx + 2, ry + 1), RIBBON_CHECK)

    # ARMS (長袖赤ワンピ + 手肌色)
    fill_rect(img, 88, 32, 6, 8, RED_DRESS)
    fill_rect(img, 94, 32, 6, 8, SKIN_SHADE)
    fill_rect(img, 80, 40, 28, 19, RED_DRESS)
    fill_rect(img, 80, 59, 28, 5, SKIN)
    fill_rect(img, 102, 59, 6, 5, SKIN_SHADE)

    fill_rect(img, 72, 96, 6, 8, RED_DRESS)
    fill_rect(img, 78, 96, 6, 8, SKIN_SHADE)
    fill_rect(img, 64, 104, 28, 19, RED_DRESS)
    fill_rect(img, 64, 123, 28, 5, SKIN)
    fill_rect(img, 86, 123, 6, 5, SKIN_SHADE)

    # LEGS (上4pxは赤ワンピ裾 + 黒白ボーダータイツ + ミントスニーカー)
    def draw_red_leg(base_x: int, base_y: int, over_x: int, over_y: int) -> None:
        fill_rect(img, base_x + 8, base_y - 8, 8, 8, RED_DRESS)
        fill_rect(img, base_x + 16, base_y - 8, 8, 8, SHOE_SOLE)
        for py in range(base_y, base_y + 18):
            rel_y = py - base_y
            for px in range(base_x, base_x + 32):
                if rel_y < 5:
                    c = RED_DRESS_DARK if rel_y == 4 else RED_DRESS
                else:
                    # 2px ごとの黒白ボーダー
                    c = STRIPE_BLACK if ((rel_y - 5) // 2) % 2 == 0 else STRIPE_WHITE
                img.putpixel((px, py), c)
        # ワンピース裾のふんわりオーバーレイ
        fill_rect(img, over_x, over_y, 32, 5, RED_DRESS)
        draw_mint_sneakers(img, base_x, base_y)

    draw_red_leg(0, 40, 0, 72)
    draw_red_leg(32, 104, 0, 104)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_path)
    print(f"Skin saved: {out_path}")


def generate_michan_tnt_hd(out_path: Path) -> None:
    """128x128 HD 姉妹お揃い緑マイクラTNT Tシャツ＋ピンクドットパンツ＋ミントスニーカー版。"""
    img = Image.new("RGBA", (128, 128), (0, 0, 0, 0))
    draw_michan_head_hd(img)

    # TORSO
    fill_rect(img, 40, 32, 16, 8, TEE_GREEN)
    fill_rect(img, 56, 32, 16, 8, TEE_GREEN_DARK)
    fill_rect(img, 32, 40, 48, 24, TEE_GREEN)
    fill_rect(img, 64, 40, 16, 24, TEE_GREEN_DARK)
    fill_hair_tex(img, 66, 40, 12, 3)
    fill_hair_tex(img, 66, 72, 12, 2)

    # 背中に 'MI'
    draw_back_text_mi(img, (255, 255, 255, 255), (36, 94, 40, 255), top_y=48)

    fill_rect(img, 45, 40, 6, 2, SKIN)
    fill_rect(img, 46, 42, 4, 1, SKIN_SHADE)

    # TNT ブロック柄
    fill_rect(img, 42, 45, 4, 4, TNT_RED)
    fill_rect(img, 42, 46, 4, 2, TNT_WHITE)
    img.putpixel((42, 46), TNT_BLACK)
    img.putpixel((44, 46), TNT_BLACK)
    fill_rect(img, 49, 45, 4, 4, TNT_WHITE)
    img.putpixel((51, 45), TNT_BLACK)
    fill_rect(img, 50, 52, 4, 4, TNT_RED)
    fill_rect(img, 50, 53, 4, 2, TNT_WHITE)
    img.putpixel((51, 53), TNT_BLACK)
    img.putpixel((53, 53), TNT_BLACK)
    fill_rect(img, 43, 53, 4, 4, CREEPER_GREEN)
    img.putpixel((43, 54), TNT_BLACK)
    img.putpixel((46, 54), TNT_BLACK)
    fill_rect(img, 44, 55, 2, 2, TNT_BLACK)

    # ARMS (半袖緑Tシャツ + 肌色)
    fill_rect(img, 88, 32, 6, 8, TEE_GREEN)
    fill_rect(img, 94, 32, 6, 8, SKIN_SHADE)
    fill_rect(img, 80, 40, 28, 10, TEE_GREEN)
    fill_rect(img, 80, 50, 28, 14, SKIN)
    fill_rect(img, 102, 50, 6, 14, SKIN_SHADE)

    fill_rect(img, 72, 96, 6, 8, TEE_GREEN)
    fill_rect(img, 78, 96, 6, 8, SKIN_SHADE)
    fill_rect(img, 64, 104, 28, 10, TEE_GREEN)
    fill_rect(img, 64, 114, 28, 14, SKIN)
    fill_rect(img, 86, 114, 6, 14, SKIN_SHADE)

    # LEGS (ピンクのドット柄パンツ + ミントスニーカー)
    def draw_dot_leg(base_x: int, base_y: int) -> None:
        fill_rect(img, base_x + 8, base_y - 8, 8, 8, PANTS_PINK)
        fill_rect(img, base_x + 16, base_y - 8, 8, 8, SHOE_SOLE)
        for py in range(base_y, base_y + 18):
            rel_y = py - base_y
            for px in range(base_x, base_x + 32):
                if (px % 4 == 1 and rel_y % 4 == 1) or (px % 4 == 3 and rel_y % 4 == 3):
                    c = PANTS_DOT
                elif (px - base_x) >= 24:
                    c = PANTS_PINK_SHADE
                else:
                    c = PANTS_PINK
                img.putpixel((px, py), c)
        draw_mint_sneakers(img, base_x, base_y)

    draw_dot_leg(0, 40)
    draw_dot_leg(32, 104)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_path)
    print(f"Skin saved: {out_path}")


if __name__ == "__main__":
    skins_dir = Path(r"c:\workspace\bird\03_engineer\family_dev\minecraft_studio\skins")
    generate_michan_red_hd(skins_dir / "MI-CHAN_red.png")
    generate_michan_tnt_hd(skins_dir / "MI-CHAN_tnt.png")
