import streamlit as st

st.title("✍️ AI ライティングツール")
st.markdown("**Google Gemini** を活用した個人用ライティングアシスタントです。左のサイドバーからツールを選んでください。")

st.divider()

tools = [
    {
        "icon": "📝",
        "title": "ブログ記事",
        "desc": "テーマを入力するだけで、SEOを意識したプロ品質のブログ記事を自動生成します。文体・文字数・キーワードもカスタマイズ可能。",
        "features": ["テーマ設定", "文字数調整", "SEOキーワード対応"],
    },
    {
        "icon": "📧",
        "title": "メール返信",
        "desc": "受信メールを貼り付けるだけで、適切な返信文を作成します。ビジネスメールから友人へのカジュアルな返信まで対応。",
        "features": ["丁寧さ調整", "日本語ビジネスメール対応", "要点指定"],
    },
    {
        "icon": "📋",
        "title": "文章要約",
        "desc": "長い文章を指定した長さに要約します。箇条書きや文章形式など、用途に合わせた要約スタイルを選択可能。",
        "features": ["長さ調整", "箇条書き/文章形式", "重点指定"],
    },
    {
        "icon": "✏️",
        "title": "文章校正",
        "desc": "文章の誤字脱字・文法・読みやすさを改善します。変更箇所と理由を明示するので、文章力の向上にも役立ちます。",
        "features": ["誤字脱字チェック", "文法改善", "読みやすさ向上"],
    },
    {
        "icon": "📱",
        "title": "SNS投稿",
        "desc": "X(Twitter)・Instagram・LinkedInなど各プラットフォームに最適化された投稿文を生成。ハッシュタグも自動提案。",
        "features": ["プラットフォーム最適化", "ハッシュタグ提案", "絵文字対応"],
    },
    {
        "icon": "🌐",
        "title": "翻訳",
        "desc": "日本語・英語・中国語など複数言語に対応した高品質な翻訳。直訳・意訳・フォーマルなど翻訳スタイルも選択可能。",
        "features": ["多言語対応", "翻訳スタイル選択", "ニュアンス保持"],
    },
]

cols = st.columns(3)
for i, tool in enumerate(tools):
    with cols[i % 3]:
        with st.container(border=True):
            st.markdown(f"### {tool['icon']} {tool['title']}")
            st.write(tool["desc"])
            for feature in tool["features"]:
                st.markdown(f"• {feature}")

st.divider()
st.markdown("""
### 🚀 使い始め方
1. サイドバーの **「⚙️ Gemini API 設定」** に API キーを入力
2. 左メニューから使いたいツールを選択
3. 入力フォームを埋めてボタンをクリック

**API キーは [Google AI Studio](https://aistudio.google.com/) から無料で取得できます。**
""")
