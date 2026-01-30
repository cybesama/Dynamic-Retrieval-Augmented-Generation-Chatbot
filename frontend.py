import streamlit as st
import requests
import time
import pandas as pd
import numpy as np


st.set_page_config(
    page_title="AI Research Assistant",
    page_icon="📑",
    layout="wide",
    initial_sidebar_state="expanded"
)


if "messages" not in st.session_state:
    st.session_state.messages = []
if "trigger_prompt" not in st.session_state:
    st.session_state.trigger_prompt = None


if "activity_log" not in st.session_state:
    st.session_state.activity_log = [0] * 24


st.markdown("""
<style>
    
    header {visibility: hidden;}
    footer {visibility: hidden;}
    
    
    .block-container {
        padding-top: 1.5rem !important; 
        padding-bottom: 5rem;
    }

    
    div[data-testid="stVerticalBlock"] > div:has(div.sticky-header) {
        position: sticky;
        top: 0;
        z-index: 999;
        background-color: #0e1117; 
        padding-top: 1rem;
        padding-bottom: 1rem;
        border-bottom: 1px solid #262730;
    }

    
    h1 {
        background: -webkit-linear-gradient(#4F8BF9, #00d2ff);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-family: 'Helvetica', sans-serif;
        margin-top: 0 !important; 
        padding-top: 0 !important;
    }

    
    .stChatMessage {
        border-radius: 15px;
        padding: 10px;
    }
    div[data-testid="metric-container"] > div > div:nth-child(2) {
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)


with st.sidebar:
    st.image("https://imgs.search.brave.com/WnQUklJn76IuLcma-WVcE0BEyz8MHMconreNv7F4UPU/rs:fit:860:0:0:0/g:ce/aHR0cHM6Ly9jZG5p/Lmljb25zY291dC5j/b20vaWxsdXN0cmF0/aW9uL3ByZW1pdW0v/dGh1bWIvYWktcm9i/b3QtaWxsdXN0cmF0/aW9uLWRvd25sb2Fk/LWluLXN2Zy1wbmct/Z2lmLWZpbGUtZm9y/bWF0cy0tYnJhaW4t/bWluZC1yZXNlYXJj/aC1zbWFydC1hcnRp/ZmljaWFsLWRpZ2l0/YWwtaW50ZWxsaWdl/bmNlLXBhY2stc2Np/ZW5jZS10ZWNobm9s/b2d5LWlsbHVzdHJh/dGlvbnMtNDU0OTA5/Ny5wbmc", width=100)
    st.title("Research Hub")
    
   
    st.markdown("### 📂 Ingest Knowledge")
    uploaded_file = st.file_uploader("Drop a PDF here to train the AI", type="pdf")
    
    if uploaded_file:
        if st.button("🧠 Process Document", use_container_width=True):
            with st.spinner("Indexing..."):
                try:
                    files = {"file": (uploaded_file.name, uploaded_file, "application/pdf")}
                    res = requests.post("http://127.0.0.1:8000/upload", files=files)
                    if res.status_code == 200:
                        st.toast("✅ Knowledge Base Updated!", icon="🎓")
                        st.session_state.messages = []
                        st.rerun()
                    else:
                        st.error("Upload failed.")
                except Exception as e:
                    st.error(f"Error: {e}")

    st.markdown("---")

    
    with st.expander("📚 Active Documents", expanded=True):
        try:
            res = requests.get("http://127.0.0.1:8000/files")
            if res.status_code == 200:
                files = res.json().get("files", [])
                if files:
                    for f in files:
                        st.caption(f"📄 {f}")
                else:
                    st.caption("No documents found.")
        except:
            st.caption("⚠️ Backend Offline")

    st.markdown("---")

    
    st.markdown("### 📊 Live Usage")
    chart_data = pd.DataFrame(st.session_state.activity_log, columns=["Queries"])
    st.bar_chart(chart_data, height=100, color="#4F8BF9")

    st.markdown("---")

    
    m_col1, m_col2, m_col3 = st.columns([1, 1, 1])
    with m_col1:
        st.metric(label="Status", value="🟢")   
    with m_col2:
        st.metric(label="Model", value="8B")
    with m_col3:
        st.metric(label="Ping", value="12ms")


header = st.container()
with header:
    st.markdown('<div class="sticky-header"></div>', unsafe_allow_html=True)
    
    col_head, col_clear = st.columns([6, 1])
    with col_head:
        st.title("📑 AI Research Assistant")
        st.caption("Upload any document and turn it into an interactive conversation.")
    
    with col_clear:
        if st.button("🗑️ Clear", use_container_width=True):
            st.session_state.messages = []
            st.session_state.trigger_prompt = None
            st.rerun()


for message in st.session_state.messages:
    avatar = "🧑‍🎓" if message["role"] == "user" else "🤖"
    with st.chat_message(message["role"], avatar=avatar):
        st.markdown(message["content"])
        if "sources" in message:
            with st.expander("🔍 Citations"):
                for src in message["sources"]:
                    st.markdown(f"- {src}")


prompt = st.chat_input("Ask a question based on your documents...")

if prompt:
    
    st.session_state.activity_log[-1] += 1
    
    
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user", avatar="🧑‍🎓"):
        st.markdown(prompt)

    
    with st.chat_message("assistant", avatar="🤖"):
        placeholder = st.empty()
        full_response = ""
        start = time.time()

        with st.spinner("Searching documents..."):
            try:
                res = requests.post("http://127.0.0.1:8000/ask", json={"query": prompt})
                latency = time.time() - start
                
                if res.status_code == 200:
                    data = res.json()
                    ans = data.get("answer", "No info found.")
                    srcs = data.get("sources", [])
                    
                    for chunk in ans.split(" "):
                        full_response += chunk + " "
                        time.sleep(0.01)
                        placeholder.markdown(full_response + "▌")
                    placeholder.markdown(full_response)
                    
                    if srcs:
                        with st.expander("🔍 Citations"):
                            for s in srcs:
                                st.markdown(f"- {s}")
                                
                    st.caption(f"⏱️ Generated in {latency:.2f}s")
                    
                    st.session_state.messages.append({
                        "role": "assistant", 
                        "content": full_response,
                        "sources": srcs
                    })
                    st.rerun()
                else:
                    st.error("Backend Error")
            except Exception as e:
                st.error(f"Connection Failed: {e}")