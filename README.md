# minecraft_studio

Minecraft 統合版（Bedrock Edition）向けのカスタムスキン・スキンパック・アドオン制作プロジェクトです。

## ディレクトリ構成

```text
minecraft_studio/
├── README.md
├── .gitignore
├── references/          # 【Git除外】参照用の写真・イラスト（.gitkeep のみ管理）
├── skins/               # スキン PNG（64x64）および出力 .mcpack
│   └── previews/        # 前後左右の確認用プレビュー画像
├── addons/              # 今後のアドオン（Behavior Pack / Resource Pack）用
└── scripts/             # スキンプレビュー・パッケージング用スクリプト
```

## 運用ルール（プライバシー保護）

* **`references/` 内の写真・イラストは絶対に Git にコミットしません**（`.gitignore` で除外済み）。
* スキンパック内のキャラ名・パック名には、必要に応じてニックネームやハンドルネームを使用してください。

## 統合版へのインポート方法

1. `scripts/pack_skins.py` で `.mcpack` ファイルを生成します。
2. Windows 統合版の場合、生成された `.mcpack` をダブルクリックすると Minecraft が起動し、自動でインポートされます。
3. スマホ・タブレットの場合、ファイルを端末に転送して Minecraft で開くことでインポートできます。
   （※Switch 等のコンソール機で使う場合は、同じ Microsoft アカウントの PC/スマホ版から Realms 経由や着せ替え機能等で利用します）
