"""複数の 64x64 スキン PNG を Minecraft 統合版用スキンパック (.mcpack) にまとめるスクリプト。"""

from __future__ import annotations

import argparse
import json
import uuid
import zipfile
from pathlib import Path


def build_mcpack(
    skins_dir: Path,
    output_path: Path,
    pack_name: str,
    skin_files: list[Path],
    slim: bool = True,
) -> None:
    """指定されたスキン PNG 群から .mcpack を生成する。"""
    if not skin_files:
        raise ValueError("パッケージに含めるスキン PNG が見つかりません。")

    pack_uuid = str(uuid.uuid5(uuid.NAMESPACE_DNS, f"manabirds.mcpack.{pack_name}"))
    module_uuid = str(uuid.uuid5(uuid.NAMESPACE_DNS, f"manabirds.mcpack.{pack_name}.module"))
    serialize_name = "".join(c if c.isalnum() else "_" for c in pack_name)
    geometry = "geometry.humanoid.customSlim" if slim else "geometry.humanoid.custom"

    manifest = {
        "format_version": 2,
        "header": {
            "name": pack_name,
            "uuid": pack_uuid,
            "version": [1, 0, 0],
        },
        "modules": [
            {
                "type": "skin_pack",
                "uuid": module_uuid,
                "version": [1, 0, 0],
            }
        ],
    }

    skins_entries = []
    lang_lines = [f"skinpack.{serialize_name}={pack_name}"]
    for sf in skin_files:
        loc_name = sf.stem
        skins_entries.append(
            {
                "localization_name": loc_name,
                "geometry": geometry,
                "texture": sf.name,
                "type": "free",
            }
        )
        lang_lines.append(f"skin.{serialize_name}.{loc_name}={loc_name}")

    skins_json = {
        "skins": skins_entries,
        "serialize_name": serialize_name,
        "localization_name": serialize_name,
    }
    lang_text = "\n".join(lang_lines) + "\n"

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("manifest.json", json.dumps(manifest, ensure_ascii=False, indent=2))
        zf.writestr("skins.json", json.dumps(skins_json, ensure_ascii=False, indent=2))
        zf.writestr("texts/en_US.lang", lang_text)
        zf.writestr("texts/ja_JP.lang", lang_text)
        for sf in skin_files:
            zf.write(sf, arcname=sf.name)

    print(f"Created mcpack ({len(skin_files)} skins): {output_path}")


def main() -> None:
    parser = argparse.ArgumentParser(description="統合版スキンパック (.mcpack) を生成")
    parser.add_argument("--name", default="Family Skins", help="スキンパック名")
    parser.add_argument("--dir", type=Path, default=Path("skins"), help="スキン PNG のディレクトリ")
    parser.add_argument("-o", "--output", type=Path, help="出力 .mcpack パス")
    parser.add_argument("--classic", action="store_true", help="クラシック腕(4px)として設定")
    args = parser.parse_args()

    skin_files = sorted(
        [p for p in args.dir.glob("*.png") if p.is_file()],
        key=lambda p: p.name,
    )
    out = args.output or args.dir / f"{args.name.replace(' ', '_')}.mcpack"
    build_mcpack(args.dir, out, args.name, skin_files, slim=not args.classic)


if __name__ == "__main__":
    main()
