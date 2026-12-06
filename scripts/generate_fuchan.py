"""FU-CHAN (姉) の Minecraft 統合版 128x128 HD スリムスキンを生成するスクリプト。"""

from __future__ import annotations

from pathlib import Path
from PIL import Image


# カラーパレット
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
EYE_LIGHT = (92, 66, 70, 255)
EYE_WHITE = (255, 255, 255, 255)

MOUTH_LINE = (158, 86, 82, 255)
MOUTH_TEETH = (252, 246, 244, 255)

# ドレス版カラー
PINK = (238, 178, 218, 255)
PINK_L = (246, 202, 232, 255)
LAVENDER = (198, 172, 238, 255)
LAVENDER_L = (218, 198, 246, 255)
SKY = (168, 212, 244, 255)
SKY_L = (196, 228, 250, 255)
MINT = (176, 234, 216, 255)
MINT_L = (204, 244, 232, 255)
DRESS_STRIPES = [PINK, LAVENDER, SKY, MINT]
DRESS_LIGHTS = [PINK_L, LAVENDER_L, SKY_L, MINT_L]

PURPLE_BASE = (146, 54, 168, 255)
PURPLE_DARK = (102, 30, 124, 255)
PURPLE_SPARKLE = (220, 138, 240, 255)
GOLD_BUCKLE = (248, 218, 108, 255)
SHOE_SOLE = (40, 26, 46, 255)

# 普段着版カラー
TEE_GREEN = (72, 158, 76, 255)
TEE_GREEN_DARK = (54, 128, 58, 255)
TEE_GREEN_LIGHT = (92, 178, 96, 255)
TNT_RED = (218, 62, 58, 255)
TNT_RED_DARK = (176, 42, 40, 255)
TNT_WHITE = (244, 242, 236, 255)
TNT_BLACK = (36, 36, 40, 255)
CREEPER_GREEN = (104, 212, 92, 255)

STRAP_BLACK = (40, 42, 48, 255)
STRAP_EDGE = (62, 66, 74, 255)
POUCH_SKY = (168, 212, 236, 255)
POUCH_SKY_DARK = (132, 178, 206, 255)
POUCH_SKY_LIGHT = (198, 230, 248, 255)

PANTS_LILAC = (208, 200, 216, 255)
PANTS_LILAC_SHADE = (186, 178, 196, 255)
STAR_PATCH = (118, 72, 140, 255)

SNEAKER_BLUE = (34, 64, 152, 255)
SNEAKER_BLUE_DARK = (24, 46, 114, 255)
SNEAKER_LIME = (164, 220, 74, 255)
SNEAKER_SOLE = (28, 30, 36, 255)


def fill_rect(img: Image.Image, x: int, y: int, w: int, h: int, color: tuple[int, int, int, int]) -> None:
    for py in range(y, y + h):
        for px in range(x, x + w):
            img.putpixel((px, py), color)


def fill_hair_tex(img: Image.Image, x: int, y: int, w: int, h: int, shine_y: int | None = None) -> None:
    for py in range(y, y + h):
        for px in range(x, x + w):
            if shine_y is not None and py == shine_y and (px % 3 != 0):
                img.putpixel((px, py), HAIR_SHINE)
            elif (px + py * 2) % 9 == 0:
                img.putpixel((px, py), HAIR_DARK)
            elif (px * 3 + py) % 13 == 0:
                img.putpixel((px, py), HAIR_LIGHT)
            else:
                img.putpixel((px, py), HAIR_BASE)


def draw_bob_head_hd(img: Image.Image, with_ribbon: bool = False) -> None:
    """128x128 HD 用：パッツン前髪＋丸みのあるボブヘア＋つぶらな瞳の頭部を描画する。"""
    # Base: Top(16,0,16,16), Bottom(32,0,16,16), Right(0,16,16,16), Front(16,16,16,16), Left(32,16,16,16), Back(48,16,16,16)
    fill_hair_tex(img, 16, 0, 16, 16)
    fill_rect(img, 32, 0, 16, 16, SKIN_SHADE)
    fill_hair_tex(img, 0, 16, 16, 16)
    fill_hair_tex(img, 32, 16, 16, 16)
    fill_hair_tex(img, 48, 16, 16, 16)

    # 側面の下側・顎まわりに少し肌を見せる
    fill_rect(img, 0, 28, 4, 4, SKIN)
    fill_rect(img, 44, 28, 4, 4, SKIN)

    # Front (16, 16, 16, 16) -> 相対 (0..15, 0..15)
    fx, fy = 16, 16
    fill_rect(img, fx, fy, 16, 16, SKIN)
    fill_rect(img, fx + 2, fy + 4, 12, 2, SKIN_SHADE)

    # パッツン前髪 (上4px、アーチ状のツヤで丸み感)
    fill_hair_tex(img, fx, fy, 16, 4)
    for bx in range(16):
        if bx in (0, 1, 2, 4, 6, 8, 10, 12, 13, 14, 15):
            img.putpixel((fx + bx, fy + 4), HAIR_BASE)
    for bx in (0, 1, 14, 15):
        img.putpixel((fx + bx, fy + 5), HAIR_BASE)

    # ベース層の上角を強めの斜めハイライトにして丸みを強調（Front/Back/Left/Right）
    for face_x in (0, 16, 32, 48):
        # 左上角
        img.putpixel((face_x, 16), HAIR_CORNER_HI)
        img.putpixel((face_x + 1, 16), HAIR_SHINE)
        img.putpixel((face_x + 2, 16), HAIR_LIGHT)
        img.putpixel((face_x, 17), HAIR_SHINE)
        img.putpixel((face_x + 1, 17), HAIR_LIGHT)
        img.putpixel((face_x, 18), HAIR_LIGHT)
        # 右上角
        img.putpixel((face_x + 15, 16), HAIR_CORNER_HI)
        img.putpixel((face_x + 14, 16), HAIR_SHINE)
        img.putpixel((face_x + 13, 16), HAIR_LIGHT)
        img.putpixel((face_x + 15, 17), HAIR_SHINE)
        img.putpixel((face_x + 14, 17), HAIR_LIGHT)
        img.putpixel((face_x + 15, 18), HAIR_LIGHT)

    # ボブのサイド髪（頬まわり）
    fill_rect(img, fx, fy + 5, 2, 11, HAIR_BASE)
    fill_rect(img, fx + 14, fy + 5, 2, 11, HAIR_BASE)
    img.putpixel((fx + 2, fy + 14), HAIR_DARK)
    img.putpixel((fx + 2, fy + 15), HAIR_BASE)
    img.putpixel((fx + 13, fy + 14), HAIR_DARK)
    img.putpixel((fx + 13, fy + 15), HAIR_BASE)

    # 目（128x128 HD かつ つぶらな 2x3 の優しい瞳）
    def draw_eye(ex: int, ey: int) -> None:
        fill_rect(img, ex, ey, 2, 2, EYE_DARK)
        fill_rect(img, ex, ey + 2, 2, 1, EYE_MID)
        img.putpixel((ex, ey), EYE_WHITE)

    draw_eye(fx + 4, fy + 8)
    draw_eye(fx + 10, fy + 8)

    # チーク（グラデーションほっぺ y=11..12）
    for cx in (fx + 2, fx + 12):
        img.putpixel((cx, fy + 11), SKIN_BLUSH)
        img.putpixel((cx + 1, fy + 11), SKIN_BLUSH)
        img.putpixel((cx, fy + 12), SKIN_BLUSH_SOFT)
        img.putpixel((cx + 1, fy + 12), SKIN_BLUSH_SOFT)

    # 口（細い1pxラインのU字スマイル：口角を少し上げて自然な笑顔に）
    img.putpixel((fx + 6, fy + 13), MOUTH_LINE)
    img.putpixel((fx + 9, fy + 13), MOUTH_LINE)
    img.putpixel((fx + 7, fy + 14), MOUTH_LINE)
    img.putpixel((fx + 8, fy + 14), MOUTH_LINE)

    # Hat Overlay: 角を落として丸いシルエットを作る（Top/Front/Back/Right/Left）
    # Top Overlay (80, 0, 16, 16): 四隅を透明にして丸く
    fill_hair_tex(img, 82, 1, 12, 14)
    fill_hair_tex(img, 81, 2, 14, 12)
    # Front Overlay (80, 16, 16, 16): 上角(x=0..1, 14..15, y=0..1)を抜く
    fill_hair_tex(img, 82, 16, 12, 3)
    fill_hair_tex(img, 80, 18, 16, 1)
    for bx in (1, 3, 5, 7, 9, 11, 13):
        img.putpixel((80 + bx, 19), HAIR_DARK)
    # サイド・バックオーバーレイ（上角を丸く抜く）
    fill_hair_tex(img, 66, 16, 8, 16)
    fill_hair_tex(img, 64, 18, 12, 14)
    fill_hair_tex(img, 102, 16, 8, 16)
    fill_hair_tex(img, 100, 18, 12, 14)
    fill_hair_tex(img, 114, 16, 12, 16)
    fill_hair_tex(img, 112, 18, 16, 14)

    # アーチ状のツヤハイライト（Front & Back）
    for hx, hy in [(84, 17), (85, 17), (86, 16), (87, 16), (88, 16), (89, 16), (90, 17), (91, 17)]:
        img.putpixel((hx, hy), HAIR_SHINE)
    for hx, hy in [(116, 19), (117, 19), (118, 18), (119, 18), (120, 18), (121, 18), (122, 19), (123, 19)]:
        img.putpixel((hx, hy), HAIR_SHINE)

    if with_ribbon:
        # 右側（画面向かって左）に小さな紫ピンクの髪飾りリボン
        fill_rect(img, 81, 19, 3, 2, PURPLE_SPARKLE)
        img.putpixel((82, 19), PURPLE_BASE)
        img.putpixel((82, 20), GOLD_BUCKLE)
        # 右側面にもリボン続き
        fill_rect(img, 76, 19, 3, 2, PURPLE_SPARKLE)
        img.putpixel((77, 19), PURPLE_BASE)


def draw_back_text_fu(img: Image.Image, fg: tuple[int, int, int, int], shadow: tuple[int, int, int, int], top_y: int = 47) -> None:
    """背中中央 (x=64..79) に 'FU' の文字を描画する (計10x5px)。"""
    # F (4x5) at x=67..70, U (4x5) at x=73..76
    pixels = [
        # F
        (67, 0), (68, 0), (69, 0), (70, 0),
        (67, 1),
        (67, 2), (68, 2), (69, 2),
        (67, 3),
        (67, 4),
        # U
        (73, 0), (76, 0),
        (73, 1), (76, 1),
        (73, 2), (76, 2),
        (73, 3), (76, 3),
        (74, 4), (75, 4),
    ]
    for px, dy in pixels:
        img.putpixel((px + 1, top_y + dy + 1), shadow)
    for px, dy in pixels:
        img.putpixel((px, top_y + dy), fg)


def generate_fuchan_dress_hd(out_path: Path) -> None:
    """128x128 HD ドレス版を生成。"""
    img = Image.new("RGBA", (128, 128), (0, 0, 0, 0))
    draw_bob_head_hd(img, with_ribbon=True)

    # TORSO: Top(40,32,16,8), Bottom(56,32,16,8), Right(32,40,8,24), Front(40,40,16,24), Left(56,40,8,24), Back(64,40,16,24)
    fill_rect(img, 40, 32, 16, 8, SKIN)
    fill_rect(img, 56, 32, 16, 8, LAVENDER)

    for face_x, face_w in [(32, 8), (40, 16), (56, 8), (64, 16)]:
        fill_rect(img, face_x, 40, face_w, 4, SKIN)
        for py in range(44, 64):
            for px in range(face_x, face_x + face_w):
                if 56 <= py <= 59:
                    # 紫キラキラベルト
                    if (px + py) % 4 == 0:
                        c = PURPLE_SPARKLE
                    elif py == 56 or py == 59:
                        c = PURPLE_DARK
                    else:
                        c = PURPLE_BASE
                else:
                    idx = ((px - face_x) // 2 + (py - 44) // 4) % len(DRESS_STRIPES)
                    c = DRESS_LIGHTS[idx] if (px + py) % 3 == 0 else DRESS_STRIPES[idx]
                img.putpixel((px, py), c)

    # 肩紐（チュール）
    for sx in (41, 42, 53, 54, 65, 66, 77, 78):
        fill_rect(img, sx, 40, 1, 4, LAVENDER_L)

    # 背中側のボブ毛先 (x=66..77, y=40..44)
    fill_hair_tex(img, 66, 40, 12, 4)
    fill_hair_tex(img, 66, 72, 12, 3)

    # 背中に 'FU' (ベルトの上 y=47..52)
    draw_back_text_fu(img, (255, 255, 255, 255), PURPLE_DARK, top_y=47)

    # Jacket Overlay (40, 72, 16, 24): 立体的な紫キラキラリボン！
    # リボン結び目 & 左右の羽
    fill_rect(img, 45, 87, 6, 5, PURPLE_DARK)
    fill_rect(img, 43, 86, 4, 6, PURPLE_BASE)
    fill_rect(img, 49, 86, 4, 6, PURPLE_BASE)
    fill_rect(img, 47, 88, 2, 3, PURPLE_SPARKLE)
    img.putpixel((44, 87), PURPLE_SPARKLE)
    img.putpixel((51, 87), PURPLE_SPARKLE)
    # リボンの垂れ
    fill_rect(img, 45, 92, 2, 3, PURPLE_BASE)
    fill_rect(img, 49, 92, 2, 3, PURPLE_BASE)

    # ARMS (Slim: 6x24x8)
    # Right Arm: Top(88,32,6,8), Bottom(94,32,6,8), Outer(80,40,8,24), Front(88,40,6,24), Inner(94,40,8,24), Back(102,40,6,24)
    fill_rect(img, 88, 32, 6, 8, SKIN)
    fill_rect(img, 94, 32, 6, 8, SKIN_SHADE)
    fill_rect(img, 80, 40, 28, 24, SKIN)
    fill_rect(img, 102, 40, 6, 24, SKIN_SHADE)

    # Left Arm: Top(72,96,6,8), Bottom(78,96,6,8), Inner(64,104,8,24), Front(72,104,6,24), Outer(78,104,8,24), Back(86,104,6,24)
    fill_rect(img, 72, 96, 6, 8, SKIN)
    fill_rect(img, 78, 96, 6, 8, SKIN_SHADE)
    fill_rect(img, 64, 104, 28, 24, SKIN)
    fill_rect(img, 86, 104, 6, 24, SKIN_SHADE)

    # LEGS (8x24x8)
    def draw_leg_hd(base_x: int, base_y: int, over_x: int, over_y: int) -> None:
        fill_rect(img, base_x + 8, base_y - 8, 8, 8, LAVENDER)
        fill_rect(img, base_x + 16, base_y - 8, 8, 8, SHOE_SOLE)
        for py in range(base_y, base_y + 24):
            rel_y = py - base_y
            for px in range(base_x, base_x + 32):
                if rel_y < 13:
                    idx = (px // 2 + rel_y // 4) % len(DRESS_STRIPES)
                    c = DRESS_LIGHTS[idx] if (px + py) % 3 == 0 else DRESS_STRIPES[idx]
                elif rel_y < 18:
                    c = SKIN
                elif rel_y < 22:
                    c = PURPLE_SPARKLE if (px + py) % 3 == 0 else PURPLE_BASE
                else:
                    c = SHOE_SOLE
                img.putpixel((px, py), c)

        # Front 面の甲・ストラップ・金バックル (Front: base_x + 8 .. base_x + 15)
        fx_leg = base_x + 8
        fill_rect(img, fx_leg + 2, base_y + 18, 4, 2, SKIN)
        fill_rect(img, fx_leg + 1, base_y + 19, 6, 1, PURPLE_DARK)
        fill_rect(img, fx_leg + 6, base_y + 18, 2, 2, GOLD_BUCKLE)

        # Overlay: スカートのふんわりフリル
        for py in range(over_y, over_y + 13):
            rel_y = py - over_y
            for px in range(over_x, over_x + 32):
                if rel_y < 12 or (px % 2 == 0):
                    idx = (px // 2 + rel_y // 4) % len(DRESS_STRIPES)
                    c = DRESS_LIGHTS[idx] if (px + py) % 4 == 0 else DRESS_STRIPES[idx]
                    img.putpixel((px, py), c)

    draw_leg_hd(0, 40, 0, 72)
    draw_leg_hd(32, 104, 0, 104)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_path)
    print(f"Skin saved: {out_path}")


def generate_fuchan_tnt_hd(out_path: Path) -> None:
    """128x128 HD 普段着版（緑マイクラTNT Tシャツ＋薄紫パンツ＋青スニーカー）を生成。"""
    img = Image.new("RGBA", (128, 128), (0, 0, 0, 0))
    draw_bob_head_hd(img, with_ribbon=False)

    # TORSO
    fill_rect(img, 40, 32, 16, 8, TEE_GREEN)
    fill_rect(img, 56, 32, 16, 8, TEE_GREEN_DARK)
    fill_rect(img, 32, 40, 48, 24, TEE_GREEN)
    fill_rect(img, 64, 40, 16, 24, TEE_GREEN_DARK)
    # 背中側のボブ毛先
    fill_hair_tex(img, 66, 40, 12, 4)
    fill_hair_tex(img, 66, 72, 12, 3)

    # 背中に 'FU'
    draw_back_text_fu(img, (255, 255, 255, 255), (36, 94, 40, 255), top_y=48)

    # Front (40, 40, 16, 24): 襟ぐり
    fill_rect(img, 45, 40, 6, 2, SKIN)
    fill_rect(img, 46, 42, 4, 1, SKIN_SHADE)

    # TNT ブロック柄1 (左胸 x=42..45, y=45..48)
    fill_rect(img, 42, 45, 4, 4, TNT_RED)
    fill_rect(img, 42, 46, 4, 2, TNT_WHITE)
    img.putpixel((42, 46), TNT_BLACK)
    img.putpixel((44, 46), TNT_BLACK)
    # 白六角形 (右胸 x=49..52, y=45..48)
    fill_rect(img, 49, 45, 4, 4, TNT_WHITE)
    img.putpixel((51, 45), TNT_BLACK)
    # TNT ブロック柄2 (右下 x=50..53, y=52..55)
    fill_rect(img, 50, 52, 4, 4, TNT_RED)
    fill_rect(img, 50, 53, 4, 2, TNT_WHITE)
    img.putpixel((51, 53), TNT_BLACK)
    img.putpixel((53, 53), TNT_BLACK)
    # クリーパー顔アイコン (左下 x=43..46, y=53..56)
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

    # LEGS (薄紫パンツ + 青スニーカー)
    def draw_casual_leg_hd(base_x: int, base_y: int, over_x: int, over_y: int, is_left: bool) -> None:
        fill_rect(img, base_x + 8, base_y - 8, 8, 8, PANTS_LILAC)
        fill_rect(img, base_x + 16, base_y - 8, 8, 8, SNEAKER_SOLE)
        for py in range(base_y, base_y + 24):
            rel_y = py - base_y
            for px in range(base_x, base_x + 32):
                if rel_y < 18:
                    c = PANTS_LILAC_SHADE if (px - base_x) >= 24 else PANTS_LILAC
                elif rel_y < 22:
                    c = SNEAKER_BLUE_DARK if rel_y == 18 else SNEAKER_BLUE
                else:
                    c = SNEAKER_SOLE
                img.putpixel((px, py), c)

        # スニーカーの黄緑ライン (Front & Outer)
        fill_rect(img, base_x + 10, base_y + 19, 4, 1, SNEAKER_LIME)
        fill_rect(img, base_x + 11, base_y + 20, 2, 1, SNEAKER_LIME)
        img.putpixel((base_x + 2, base_y + 19), SNEAKER_LIME)
        img.putpixel((base_x + 3, base_y + 20), SNEAKER_LIME)
        img.putpixel((base_x + 4, base_y + 19), SNEAKER_LIME)
        img.putpixel((base_x + 5, base_y + 20), SNEAKER_LIME)

        if is_left:
            # 左膝の紫星パッチ (十字型 3x3)
            sx, sy = base_x + 11, base_y + 10
            fill_rect(img, sx, sy + 1, 3, 1, STAR_PATCH)
            fill_rect(img, sx + 1, sy, 1, 3, STAR_PATCH)

    draw_casual_leg_hd(0, 40, 0, 72, is_left=False)
    draw_casual_leg_hd(32, 104, 0, 104, is_left=True)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_path)
    print(f"Skin saved: {out_path}")


if __name__ == "__main__":
    skins_dir = Path(r"c:\workspace\bird\03_engineer\family_dev\minecraft_studio\skins")
    generate_fuchan_dress_hd(skins_dir / "FU-CHAN_dress.png")
    generate_fuchan_tnt_hd(skins_dir / "FU-CHAN_tnt.png")
