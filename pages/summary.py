import logging
import streamlit as st
from utils.gemini_client import stream_response, get_api_key

st.title("📋 文章要約")
st.caption("長い文章を指定した長さ・形式で要約します")

with st.form("summary_form"):
    text = st.text_area(
        "要約したい文章 *",
        placeholder="ここに要約したいテキストを貼り付けてください...",
        height=300,
    )

    col1, col2 = st.columns(2)
    with col1:
        length = st.radio(
            "要約の長さ",
            ["短め（100文字程度）", "標準（300文字程度）", "詳細（500文字程度）"],
        )
        format_type = st.radio(
            "形式",
            ["文章形式", "箇条書き", "見出し付き箇条書き"],
        )
    with col2:
        focus = st.text_area(
            "重点を置くポイント（任意）",
            placeholder="例: コスト面の情報を中心に、日付・数字を含めて",
            height=100,
        )
        target_use = st.selectbox(
            "用途",
            ["一般的な要約", "会議・打ち合わせ用", "報告書・レポート用", "SNSシェア用", "社内共有用"],
        )

    submitted = st.form_submit_button(
        "📋 要約する", type="primary", use_container_width=True
    )

if submitted:
    if not text.strip():
        st.error("要約したい文章を入力してください")
    elif not get_api_key():
        st.error("サイドバーから Gemini API キーを設定してください")
    else:
        prompt = f"""あなたは優秀な文章要約の専門家です。以下の条件で文章を要約してください。

【要約する文章】
{text}

【要約の長さ】{length}
【形式】{format_type}
【重点ポイント】{focus or "特になし、全体をバランスよく"}
【用途】{target_use}

重要な情報を漏らさず、指定した長さと形式で要約してください。
原文の意図やニュアンスを正確に反映させてください。"""

        st.divider()
        st.subheader("要約結果")

        try:
            result = st.write_stream(stream_response(prompt))
            st.divider()

            col1, col2 = st.columns(2)
            with col1:
                st.metric("原文字数", f"{len(text):,} 文字")
            with col2:
                if result:
                    st.metric("要約後文字数", f"{len(result):,} 文字")

            st.download_button(
                "📥 要約をダウンロード",
                data=result,
                file_name="summary.txt",
                mime="text/plain",
                use_container_width=True,
            )
        except Exception as e:
            logging.error(f"Gemini API error: {e}")
            st.error("AI の応答中にエラーが発生しました。APIキーを確認するか、しばらく待ってから再試行してください。")
