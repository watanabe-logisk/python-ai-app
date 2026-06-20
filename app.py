import streamlit as st

from utils.gemini_client import get_api_key

st.set_page_config(
    page_title="AI ライティングツール",
    page_icon="✍️",
    layout="wide",
    initial_sidebar_state="expanded",
)

with st.sidebar:
    st.markdown("## ✍️ AI ライティング")
    st.divider()
    st.markdown("**⚙️ Gemini API 設定**")

    current_key = get_api_key()
    api_key_input = st.text_input(
        "API キー",
        value=current_key,
        type="password",
        placeholder="AIza...",
        help="Google AI Studio (aistudio.google.com) から無料で取得できます",
    )

    if api_key_input != current_key:
        st.session_state.gemini_api_key = api_key_input

    if get_api_key():
        st.success("✅ API キー設定済み")
    else:
        st.warning("⚠️ API キーを入力してください")

    st.divider()
    st.caption("Powered by Google Gemini 2.0 Flash")

pages = {
    "メイン": [
        st.Page("pages/home.py", title="ホーム", icon="🏠"),
    ],
    "ライティングツール": [
        st.Page("pages/blog.py", title="ブログ記事", icon="📝"),
        st.Page("pages/email.py", title="メール返信", icon="📧"),
        st.Page("pages/summary.py", title="文章要約", icon="📋"),
        st.Page("pages/proofread.py", title="文章校正", icon="✏️"),
        st.Page("pages/sns.py", title="SNS投稿", icon="📱"),
        st.Page("pages/translate.py", title="翻訳", icon="🌐"),
    ],
}

pg = st.navigation(pages)
pg.run()
