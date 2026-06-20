# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## アプリの起動

```bash
streamlit run app.py
```

## 環境設定

`GEMINI_API_KEY` が必須。`.env.example` を `.env` にコピーしてキーを設定する:

```bash
cp .env.example .env
# .env に GEMINI_API_KEY=AIza... を記載
```

APIキーはサイドバーのUIから実行時に入力することも可能（`st.session_state.gemini_api_key` に保存される）。

## アーキテクチャ

- **エントリーポイント:** `app.py` — ページ登録とサイドバーのAPIキー設定のみ
- **ページ:** `pages/` ディレクトリに配置。`app.py` の `pages` 辞書に `st.Page(...)` を追加することで有効になる
- **AIクライアント:** `utils/gemini_client.py` の `stream_response(prompt)` を使う。すべてのAI呼び出しはこの関数を経由すること
- **モデル:** `gemini-2.0-flash`（`utils/gemini_client.py` の `MODEL_NAME` で定義）

## 新しいページの追加手順

1. `pages/<name>.py` を作成
2. `app.py` の `pages` 辞書に `st.Page("pages/<name>.py", title="...", icon="...")` を追加
3. AI生成には `from utils.gemini_client import stream_response` をインポートして使用

## テスト・リント

テストフレームワークは未導入。リントには ruff を使用:

```bash
# 開発用依存関係のインストール
pip install -r requirements-dev.txt

# リントチェック
ruff check .

# 自動修正
ruff check --fix .

# フォーマット
ruff format .
```

設定は `ruff.toml` で管理。
