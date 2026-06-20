import logging
import streamlit as st
from utils.gemini_client import stream_response, get_api_key

st.title("📧 メール返信文作成")
st.caption("受信メールを貼り付けるだけで、最適な返信文を生成します")

with st.form("email_form"):
    received_email = st.text_area(
        "受信したメールの内容 *",
        placeholder="ここに受信メールの内容を貼り付けてください...",
        height=200,
    )

    reply_points = st.text_area(
        "返信の要点・意図",
        placeholder="例: 来週の打ち合わせは水曜日でOKです。資料は事前に送ります。",
        height=100,
    )

    col1, col2 = st.columns(2)
    with col1:
        politeness = st.selectbox(
            "丁寧さのレベル",
            ["ビジネス丁寧語（フォーマル）", "一般的な敬語（標準）", "カジュアル（友人・知人）"],
        )
        sender_name = st.text_input("差出人名（署名用）", placeholder="例: 田中 太郎")
    with col2:
        sender_company = st.text_input(
            "会社名・部署（任意）", placeholder="例: 株式会社〇〇 営業部"
        )
        language = st.selectbox("返信言語", ["日本語", "英語", "日英両方"])

    additional = st.text_area(
        "その他の指示",
        placeholder="例: お詫びの言葉を冒頭に入れてください",
        height=80,
    )

    submitted = st.form_submit_button(
        "✉️ 返信文を生成する", type="primary", use_container_width=True
    )

if submitted:
    if not received_email:
        st.error("受信メールの内容を入力してください")
    elif not get_api_key():
        st.error("サイドバーから Gemini API キーを設定してください")
    else:
        signature_parts = [p for p in [sender_company, sender_name] if p]
        signature = "\n".join(signature_parts) if signature_parts else "（署名なし）"

        prompt = f"""あなたはプロのビジネスコミュニケーション専門家です。以下の条件でメールの返信文を作成してください。

【受信メール】
{received_email}

【返信の要点・意図】
{reply_points or "メール内容に適切に返信する"}

【丁寧さのレベル】{politeness}
【返信言語】{language}
【差出人署名】{signature}
【追加指示】{additional or "なし"}

返信メールの構成:
- 適切な宛名と挨拶
- 受信メールへの感謝または応答
- 返信の要点を明確に伝える本文
- 丁寧な締めの言葉
- 署名（指定がある場合）

自然で読みやすい返信文を作成してください。"""

        st.divider()
        st.subheader("生成された返信文")

        try:
            result = st.write_stream(stream_response(prompt))
            st.divider()
            st.download_button(
                "📥 テキストをダウンロード",
                data=result,
                file_name="email_reply.txt",
                mime="text/plain",
                use_container_width=True,
            )
        except Exception as e:
            logging.error(f"Gemini API error: {e}")
            st.error("AI の応答中にエラーが発生しました。APIキーを確認するか、しばらく待ってから再試行してください。")
