import logging
import streamlit as st
from utils.gemini_client import stream_response, get_api_key

st.title("🌐 翻訳")
st.caption("自然で高品質な翻訳を提供します")

LANGUAGES = [
    "日本語", "英語", "中国語（簡体字）", "中国語（繁体字）", "韓国語",
    "フランス語", "スペイン語", "ドイツ語", "イタリア語", "ポルトガル語",
    "アラビア語", "ロシア語",
]

with st.form("translate_form"):
    col1, col2 = st.columns(2)
    with col1:
        source_lang = st.selectbox("翻訳元の言語", ["自動検出"] + LANGUAGES)
    with col2:
        target_lang = st.selectbox("翻訳先の言語", LANGUAGES, index=1)

    text = st.text_area(
        "翻訳するテキスト *",
        placeholder="ここに翻訳したいテキストを入力してください...",
        height=200,
    )

    col1, col2 = st.columns(2)
    with col1:
        style = st.selectbox(
            "翻訳スタイル",
            ["自然な意訳（推奨）", "直訳（原文に忠実）", "フォーマル（ビジネス・公式）", "カジュアル（日常・会話）"],
        )
        show_notes = st.checkbox("翻訳メモ・注意点を表示する", value=False)
    with col2:
        preserve_format = st.checkbox("改行・段落構成を維持する", value=True)
        back_translate = st.checkbox("逆翻訳も表示する（精度確認用）", value=False)

    additional = st.text_area(
        "文脈・背景情報（任意）",
        placeholder="例: ビジネスメールの文章です\n例: 技術文書のため専門用語を正確に訳してください",
        height=80,
    )

    submitted = st.form_submit_button(
        "🌐 翻訳する", type="primary", use_container_width=True
    )

if submitted:
    if not text.strip():
        st.error("翻訳するテキストを入力してください")
    elif source_lang != "自動検出" and source_lang == target_lang:
        st.error("翻訳元と翻訳先の言語を別々に設定してください")
    elif not get_api_key():
        st.error("サイドバーから Gemini API キーを設定してください")
    else:
        format_note = (
            "原文の改行・段落構成をそのまま維持してください。"
            if preserve_format
            else "読みやすいように適宜整形してください。"
        )
        notes_request = (
            "\n\n翻訳後に「【翻訳メモ】」として、文化的なニュアンスや翻訳が難しかった点があれば説明してください。"
            if show_notes
            else ""
        )
        source_for_back = source_lang if source_lang != "自動検出" else "元の言語"
        back_translate_request = (
            f"\n\n翻訳文を{source_for_back}に逆翻訳したものも「【逆翻訳（精度確認）】」として提示してください。"
            if back_translate
            else ""
        )

        prompt = f"""あなたはプロの翻訳家です。以下のテキストを翻訳してください。

【翻訳元言語】{source_lang}
【翻訳先言語】{target_lang}
【翻訳スタイル】{style}
【フォーマット】{format_note}
【文脈・背景】{additional or "なし"}

【翻訳するテキスト】
{text}

まず翻訳文のみを出力してください。原文の意味・ニュアンス・文化的背景を適切に反映させ、{target_lang}として自然な文章にしてください。{notes_request}{back_translate_request}"""

        st.divider()
        st.subheader(f"翻訳結果（→ {target_lang}）")

        try:
            result = st.write_stream(stream_response(prompt))
            st.divider()

            col1, col2 = st.columns(2)
            with col1:
                st.metric("原文字数", f"{len(text):,} 文字")
            with col2:
                if result:
                    st.metric("翻訳後文字数", f"{len(result):,} 文字")

            st.download_button(
                "📥 翻訳結果をダウンロード",
                data=result,
                file_name=f"translation_{target_lang}.txt",
                mime="text/plain",
                use_container_width=True,
            )
        except Exception as e:
            logging.error(f"Gemini API error: {e}")
            st.error("AI の応答中にエラーが発生しました。APIキーを確認するか、しばらく待ってから再試行してください。")
