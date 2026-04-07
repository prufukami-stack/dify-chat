import streamlit as st
import requests
import os
from dotenv import load_dotenv

load_dotenv()

DIFY_API_KEY = os.getenv("DIFY_API_KEY")
BASE_URL = "https://api.dify.ai/v1"

st.set_page_config(
    page_title="Deep Wealth AI チャット",
    page_icon="💰",
    layout="wide"
)

st.markdown("""
<style>
    .main-header {
        background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
        padding: 2rem;
        border-radius: 12px;
        margin-bottom: 2rem;
        text-align: center;
    }
    .main-header h1 {
        color: #e2b96f;
        font-size: 2rem;
        margin: 0;
    }
    .main-header p {
        color: #a0aec0;
        margin: 0.5rem 0 0;
    }
    .stChatMessage {
        border-radius: 12px;
        margin-bottom: 1rem;
    }
    .sidebar-info {
        background: #f7f9fc;
        padding: 1rem;
        border-radius: 8px;
        border-left: 4px solid #e2b96f;
        margin-bottom: 1rem;
        font-size: 0.85rem;
        color: #4a5568;
    }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="main-header">
    <h1>💰 Deep Wealth AI チャット</h1>
    <p>お金と健康の専門AIアシスタント | Deep Wealth Partners</p>
</div>
""", unsafe_allow_html=True)

if "messages" not in st.session_state:
    st.session_state.messages = []
if "conversation_id" not in st.session_state:
    st.session_state.conversation_id = ""

with st.sidebar:
    st.image("https://via.placeholder.com/200x60/1a1a2e/e2b96f?text=Deep+Wealth", width=200)
    st.markdown("---")
    st.markdown("""
    <div class="sidebar-info">
    <b>🎯 相談できること</b><br>
    💰 資産運用・NISA・iDeCo<br>
    🛡️ 保険の見直し・選び方<br>
    🏢 事業承継・M&A<br>
    ❤️ 健康とお金の両立
    </div>
    """, unsafe_allow_html=True)
    st.markdown("---")
    if st.button("🔄 会話をリセット", use_container_width=True):
        st.session_state.messages = []
        st.session_state.conversation_id = ""
        st.rerun()
    st.markdown("---")
    st.caption("© 2026 Deep Wealth Partners")

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("ご質問をどうぞ（例：NISAについて教えてください）"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    headers = {
        "Authorization": f"Bearer {DIFY_API_KEY}",
        "Content-Type": "application/json"
    }
    payload = {
        "inputs": {},
        "query": prompt,
        "response_mode": "blocking",
        "conversation_id": st.session_state.conversation_id,
        "user": "streamlit-user"
    }

    with st.chat_message("assistant"):
        with st.spinner("考え中..."):
            try:
                response = requests.post(
                    f"{BASE_URL}/chat-messages",
                    headers=headers,
                    json=payload
                )
                data = response.json()
                answer = data.get("answer", "エラーが発生しました")
                st.session_state.conversation_id = data.get("conversation_id", "")
                st.markdown(answer)
                st.session_state.messages.append({"role": "assistant", "content": answer})
            except Exception as e:
                st.error(f"エラー: {e}")
