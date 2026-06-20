import logging
import streamlit as st
from utils.gemini_client import stream_response, get_api_key

st.title("📱 SNS投稿文生成")
st.caption("各プラットフォームに最適化された投稿文を生成します")

PLATFORMS = {
    "X (Twitter)": {"limit": 140, "note": "140文字以内（日本語）、短く端的に"},
    "Instagram": {"limit": 2200, "note": "ビジュアル補足型、改行多め、ハッシュタグ多め"},
    "LinkedIn": {"limit": 3000, "note": "プロフェッショナル向け、ビジネス・キャリア文脈"},
    "Facebook": {"limit": None, "note": "友人・知人向け、詳細な説明も可"},
    "Threads": {"limit": 500, "note": "500文字以内、自然な会話調"},
    "Note（ブログ）": {"limit": None, "note": "記事の導入・見出し・まとめを含む"},
}

with st.form("sns_form"):
    topic = st.text_area(
        "投稿のテーマ・内容 *",
        placeholder="例: 新しいカフェを発見した話\n例: プロジェクトが完成した報告\n例: 読んだ本の感想",
        height=120,
    )

    col1, col2 = st.columns(2)
    with col1:
        platform = st.selectbox("プラットフォーム", list(PLATFORMS.keys()))
        tone = st.selectbox(
            "トーン",
            ["カジュアル・フレンドリー", "プロフェッショナル", "エモーショナル・共感的", "情報発信・教育的", "ユーモラス・軽快"],
        )
        count = st.number_input("生成するパターン数", min_value=1, max_value=3, value=2)
    with col2:
        use_emoji = st.checkbox("絵文字を使用する", value=True)
        use_hashtag = st.checkbox("ハッシュタグを追加する", value=True)
        hashtag_count = st.slider("ハッシュタグ数", 1, 15, 5, disabled=not use_hashtag)
        include_cta = st.checkbox("CTA を含める（コメント・フォローを促す）", value=False)

    additional = st.text_area(
        "含めたいキーワードや追加情報",
        placeholder="例: 〇〇カフェ、渋谷、おすすめ",
        height=80,
    )

    submitted = st.form_submit_button(
        "📱 投稿文を生成する", type="primary", use_container_width=True
    )

if submitted:
    if not topic.strip():
        st.error("投稿のテーマ・内容を入力してください")
    elif not get_api_key():
        st.error("サイドバーから Gemini API キーを設定してください")
    else:
        platform_info = PLATFORMS[platform]
        limit_note = (
            f"文字数制限: {platform_info['limit']}文字以内"
            if platform_info["limit"]
            else "文字数: 制限なし"
        )
        hashtag_note = (
            f"最後に{hashtag_count}個のハッシュタグを追加する" if use_hashtag else "ハッシュタグは追加しない"
        )

        prompt = f"""あなたはSNSマーケティングの専門家です。以下の条件で{platform}の投稿文を{count}パターン生成してください。

【投稿内容・テーマ】
{topic}

【プラットフォーム】{platform}
【プラットフォームの特性】{platform_info['note']}
【{limit_note}】
【トーン】{tone}
【絵文字】{"使用する" if use_emoji else "使用しない"}
【ハッシュタグ】{hashtag_note}
【CTA】{"コメントやフォローを促すCTAを含める" if include_cta else "CTAは不要"}
【キーワード・追加情報】{additional or "なし"}

各パターンを「--- パターン 1 ---」のように明確に区切って出力してください。
それぞれ異なるアプローチ・切り口で魅力的な投稿文を作成してください。"""

        st.divider()
        st.subheader(f"{platform} 投稿文")

        if platform_info["limit"]:
            st.info(f"💡 {platform} の文字数上限: {platform_info['limit']:,}文字")

        try:
            result = st.write_stream(stream_response(prompt))
            st.divider()
            st.download_button(
                "📥 投稿文をダウンロード",
                data=result,
                file_name=f"sns_{platform.replace(' ', '_').replace('(', '').replace(')', '')}.txt",
                mime="text/plain",
                use_container_width=True,
            )
        except Exception as e:
            logging.error(f"Gemini API error: {e}")
            st.error("AI の応答中にエラーが発生しました。APIキーを確認するか、しばらく待ってから再試行してください。")
