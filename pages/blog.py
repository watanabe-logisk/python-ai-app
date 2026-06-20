import logging
import re
import streamlit as st
from utils.gemini_client import stream_response, get_api_key

st.title("📝 ブログ記事執筆")
st.caption("テーマを入力するだけで、読者を惹きつけるブログ記事を生成します")

with st.form("blog_form"):
    theme = st.text_input(
        "テーマ / タイトル *",
        placeholder="例: 初心者向けPythonプログラミングの始め方",
    )

    col1, col2 = st.columns(2)
    with col1:
        audience = st.text_input(
            "ターゲット読者",
            placeholder="例: プログラミング初心者、30代会社員",
        )
        tone = st.selectbox(
            "文体・トーン",
            ["です・ます調（丁寧）", "だ・である調（硬め）", "カジュアル（親しみやすい）"],
        )
    with col2:
        length = st.select_slider(
            "目安文字数",
            options=[500, 800, 1000, 1500, 2000, 3000],
            value=1500,
        )
        sections = st.number_input("見出し数", min_value=2, max_value=8, value=4)

    keywords = st.text_input(
        "SEOキーワード（カンマ区切り）",
        placeholder="例: Python, プログラミング入門, 初心者",
    )
    additional = st.text_area(
        "その他の指示・要望",
        placeholder="例: 具体的なコード例を含めてください",
        height=80,
    )

    submitted = st.form_submit_button(
        "✍️ 記事を生成する", type="primary", use_container_width=True
    )

if submitted:
    if not theme:
        st.error("テーマを入力してください")
    elif not get_api_key():
        st.error("サイドバーから Gemini API キーを設定してください")
    else:
        prompt = f"""あなたはプロのブログライターです。以下の条件で高品質なブログ記事を執筆してください。

【テーマ/タイトル】{theme}
【ターゲット読者】{audience or "一般の読者"}
【文体・トーン】{tone}
【目安文字数】約{length}文字
【SEOキーワード】{keywords or "なし"}
【見出し数】約{sections}個の見出しを使用
【追加指示】{additional or "なし"}

記事の構成:
- 魅力的な導入部（読者の課題や興味に共感するオープニング）
- 本文（{sections}個の見出しで構成、各セクションを詳しく説明）
- まとめ（要点の整理と行動を促すクロージング）

Markdownフォーマットで記述し、SEOキーワードを自然な形で本文に組み込んでください。
読者に価値を提供し、最後まで読みたくなる記事を作成してください。"""

        st.divider()
        st.subheader("生成された記事")

        try:
            result = st.write_stream(stream_response(prompt))

            st.divider()
            col1, col2 = st.columns(2)
            with col1:
                safe_name = re.sub(r'[^\w\-]', '_', theme[:20])
                st.download_button(
                    "📥 Markdownでダウンロード",
                    data=result,
                    file_name=f"blog_{safe_name}.md",
                    mime="text/markdown",
                    use_container_width=True,
                )
            with col2:
                st.download_button(
                    "📄 テキストでダウンロード",
                    data=result,
                    file_name=f"blog_{safe_name}.txt",
                    mime="text/plain",
                    use_container_width=True,
                )
        except Exception as e:
            logging.error(f"Gemini API error: {e}")
            st.error("AI の応答中にエラーが発生しました。APIキーを確認するか、しばらく待ってから再試行してください。")
