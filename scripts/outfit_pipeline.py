"""写真から新髪型・新洋服を検知し、128x128 HD スキン＆.mcpack を自動生成するパイプライン。"""

from __future__ import annotations

import argparse
import io
import json
import os
import sys
from pathlib import Path
from typing import Any

from dotenv import load_dotenv
from google import genai
from google.genai import types
from PIL import Image

from pack_skins import build_mcpack
from preview_skin import render_preview
from skin_engine import generate_skin_from_spec

# Import shared token logger from bird/shared if available
_BIRD_SHARED = Path(__file__).resolve().parents[4] / "shared"
if _BIRD_SHARED.exists() and str(_BIRD_SHARED) not in sys.path:
    sys.path.insert(0, str(_BIRD_SHARED))
try:
    from token_logger import log_usage
except ImportError:
    def log_usage(*_args: Any, **_kwargs: Any) -> dict[str, Any]:
        return {}


BASE_DIR = Path(__file__).resolve().parent.parent
SKINS_DIR = BASE_DIR / "skins"
REFS_DIR = BASE_DIR / "references"
KNOWN_PATH = BASE_DIR / "known_outfits.json"


def load_known() -> dict[str, Any]:
    return json.loads(KNOWN_PATH.read_text(encoding="utf-8"))


def save_known(data: dict[str, Any]) -> None:
    KNOWN_PATH.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def strip_exif_jpeg(raw_bytes: bytes, max_edge: int = 768) -> bytes:
    """EXIF を除去したリサイズ済み JPEG バイト列を返す（トークン削減用）。"""
    img = Image.open(io.BytesIO(raw_bytes)).convert("RGB")
    if max_edge > 0:
        img.thumbnail((max_edge, max_edge))
    buf = io.BytesIO()
    img.save(buf, format="JPEG", quality=82)
    return buf.getvalue()


def analyze_outfit(client: genai.Client, model: str, image_bytes: bytes, known: dict[str, Any]) -> dict[str, Any]:
    """Gemini で写真を解析し、誰の・新髪型/新洋服か＋スキン生成パラメータを返す。"""
    known_summary = json.dumps(known.get("members", {}), ensure_ascii=False, indent=2)
    prompt = f"""
あなたは家族向け Minecraft スキン制作アシスタントです。
添付された写真を見て、以下の既知メンバー・既知スタイル一覧と照合し、JSON のみを出力してください。

既知メンバー・スタイル一覧:
{known_summary}

出力 JSON スキーマ:
{{
  "member": "FU-CHAN | MI-CHAN | PAPA | MAMA | unknown",
  "is_clear_outfit": true/false,
  "is_new_hairstyle": true/false,
  "is_new_outfit": true/false,
  "matched_outfit_id": "既知のoutfit id (新規なら空文字)",
  "new_outfit_id": "新規の場合の短い英語snake_case ID (例: yellow_hoodie, ponytail_blue)",
  "description": "日本語で髪型と服装の簡潔な説明",
  "skin_spec": {{
    "hairstyle": "bob | ponytail | twintails | short | long",
    "bangs": "straight | light | side_part | short",
    "hair_color": "#RRGGBB",
    "hair_accessory_color": "#RRGGBB または null",
    "top_color": "#RRGGBB",
    "top_pattern": "solid | striped | check",
    "sleeve": "short | long | sleeveless",
    "bottom_color": "#RRGGBB",
    "bottom_pattern": "solid | dots | stripes",
    "bottom_accent_color": "#RRGGBB",
    "shoe_color": "#RRGGBB",
    "shoe_accent_color": "#RRGGBB",
    "blush": true/false
  }}
}}
"""
    thinking_level = os.getenv("GEMINI_THINKING_LEVEL", "MINIMAL").strip().upper()
    cfg_kwargs: dict[str, Any] = {"response_mime_type": "application/json"}
    if thinking_level and model.startswith("gemini-3"):
        cfg_kwargs["thinking_config"] = types.ThinkingConfig(thinking_level=thinking_level)

    resp = client.models.generate_content(
        model=model,
        contents=[
            types.Part.from_bytes(data=image_bytes, mime_type="image/jpeg"),
            prompt,
        ],
        config=types.GenerateContentConfig(**cfg_kwargs),
    )
    log_usage("minecraft-studio", "analyze_outfit", model, resp)
    return json.loads(resp.text)


def process_image_bytes(
    client: genai.Client,
    model: str,
    raw_bytes: bytes,
    label: str,
    known: dict[str, Any],
    dry_run: bool = False,
) -> bool:
    """1枚の画像を解析し、新髪型・新洋服ならスキン生成を行う。生成したら True を返す。"""
    clean_bytes = strip_exif_jpeg(raw_bytes)
    res = analyze_outfit(client, model, clean_bytes, known)
    print(f"[{label}] Analysis:", json.dumps(res, ensure_ascii=False))

    member = res.get("member", "unknown")
    if member not in known.get("members", {}):
        print(f"[{label}] Skip: unknown member ({member})")
        return False
    if not res.get("is_clear_outfit", False):
        print(f"[{label}] Skip: outfit not clear enough")
        return False
    if not (res.get("is_new_hairstyle", False) or res.get("is_new_outfit", False)):
        print(f"[{label}] Skip: matched known outfit '{res.get('matched_outfit_id')}'")
        return False

    new_id = res.get("new_outfit_id") or "custom"
    skin_filename = f"{member}_{new_id}.png"
    skin_path = SKINS_DIR / skin_filename
    if skin_path.exists():
        print(f"[{label}] Skip: {skin_filename} already exists")
        return False

    if dry_run:
        print(f"[{label}] Dry-run: would generate {skin_filename}")
        return False

    m_info = known["members"][member]
    spec = dict(res.get("skin_spec", {}))
    spec["slim"] = bool(m_info.get("slim", True))
    spec["back_text"] = m_info.get("back_text", "")

    generate_skin_from_spec(spec, skin_path)
    render_preview(
        skin_path,
        SKINS_DIR / "previews" / f"{skin_path.stem}_preview.png",
        slim=spec["slim"],
    )

    m_info.setdefault("outfits", []).append(
        {
            "id": new_id,
            "description": res.get("description", ""),
            "skin_file": skin_filename,
            "hairstyle": spec.get("hairstyle", "bob"),
        }
    )
    save_known(known)
    print(f"[{label}] Registered new outfit: {skin_filename}")
    return True


def main() -> None:
    load_dotenv(BASE_DIR / ".env")
    parser = argparse.ArgumentParser(description="新髪型・新洋服の自動検知＆スキン生成パイプライン")
    parser.add_argument("--dry-run", action="store_true", help="解析のみ行いファイル生成はしない")
    parser.add_argument("--limit", type=int, default=10, help="1回の最大処理枚数")
    parser.add_argument(
        "--model",
        default=os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite"),
        help="Gemini モデル (default: gemini-3.5-flash-lite)",
    )
    args = parser.parse_args()

    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY が .env に設定されていません。")

    client = genai.Client(api_key=api_key)
    known = load_known()

    img_files = sorted(
        [p for p in REFS_DIR.iterdir() if p.is_file() and p.suffix.lower() in {".jpg", ".jpeg", ".png", ".webp"}],
        key=lambda p: p.name,
    )[: args.limit]

    if not img_files:
        print(f"処理対象の画像がありません: {REFS_DIR}")
        return

    generated_any = False
    for img_path in img_files:
        if process_image_bytes(client, args.model, img_path.read_bytes(), img_path.name, known, dry_run=args.dry_run):
            generated_any = True

    if generated_any and not args.dry_run:
        skin_files = sorted([p for p in SKINS_DIR.glob("*.png") if p.is_file()], key=lambda p: p.name)
        pack_name = known.get("pack_name", "Family Skins")
        build_mcpack(
            SKINS_DIR,
            SKINS_DIR / f"{pack_name.replace(' ', '_')}.mcpack",
            pack_name,
            skin_files,
            known_outfits_path=KNOWN_PATH,
        )


if __name__ == "__main__":
    main()
