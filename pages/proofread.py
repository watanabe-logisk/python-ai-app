import logging
import streamlit as st
from utils.gemini_client import stream_response, get_api_key

st.title("✏️ 文章校正・改善")
st.caption("文章の誤字脱字・文法・読みやすさを改善します")

with st.form("proofread_form"):
    text = st.text_area(
        "校正したい文章 *",
        placeholder="ここに校正・改善したい文章を貼り付けてください...",
        height=250,
    )

    col1, col2 = st.columns(2)
    with col1:
        style = st.selectbox(
            "目標とする文体",
            [
                "現在の文体を維持",
                "ビジネス文書（フォーマル）",
                "ブログ・Web記事（親しみやすい）",
                "学術・報告書（硬め）",
            ],
        )
        focus_points = st.multiselect(
            "改善ポイント",
            ["誤字・脱字", "文法・語法", "読みやすさ・流れ", "表現の豊かさ", "敬語・丁寧語", "冗長な表現を削除"],
            default=["誤字・脱字", "文法・語法", "読みやすさ・流れ"],
        )
    with col2:
        output_style = st.radio(
            "出力スタイル",
            ["校正後の文章のみ", "校正後の文章 + 変更点の説明", "変更点の説明のみ"],
        )
        preserve_intent = st.checkbox("筆者の意図・個性を最大限維持する", value=True)

    additional = st.text_area(
        "その他の指示",
        placeholder="例: 句読点の使い方に注意してください",
        height=80,
    )

    submitted = st.form_submit_button(
        "✏️ 校正する", type="primary", use_container_width=True
    )

if submitted:
    if not text.strip():
        st.error("校正したい文章を入力してください")
    elif not focus_points:
        st.error("改善ポイントを1つ以上選択してください")
    elif not get_api_key():
        st.error("サイドバーから Gemini API キーを設定してください")
    else:
        intent_note = (
            "筆者の意図・個性・スタイルを最大限維持してください。"
            if preserve_intent
            else "必要に応じて大幅に改善してください。"
        )

        format_instruction = ""
        if output_style == "校正後の文章 + 変更点の説明":
            format_instruction = """
以下のフォーマットで出力してください:
**【校正後の文章】**
（校正後の文章を記載）

**【変更点と理由】**
（変更した箇所と理由を箇条書きで記載）"""
        elif output_style == "変更点の説明のみ":
            format_instruction = "\n変更点と理由のみを箇条書きで出力してください。"

        prompt = f"""あなたはプロの文章校正者・編集者です。以下の条件で文章を校正・改善してください。

【校正する文章】
{text}

【目標文体】{style}
【改善ポイント】{', '.join(focus_points)}
【出力スタイル】{output_style}
【スタイル保持】{intent_note}
【追加指示】{additional or "なし"}
{format_instruction}"""

        st.divider()
        st.subheader("校正結果")

        try:
            result = st.write_stream(stream_response(prompt))
            st.divider()
            st.download_button(
                "📥 校正結果をダウンロード",
                data=result,
                file_name="proofread_result.txt",
                mime="text/plain",
                use_container_width=True,
            )
        except Exception as e:
            logging.error(f"Gemini API error: {e}")
            st.error("AI の応答中にエラーが発生しました。APIキーを確認するか、しばらく待ってから再試行してください。")
