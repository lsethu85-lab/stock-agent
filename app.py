import streamlit as st
from agent import analyze

st.set_page_config(page_title="Stock Agent", page_icon="📈")
st.title("📈 AI Stock Analyst")
st.caption("Powered by LLaMA 3.1 70B on Groq")

with st.sidebar:
    st.header("Quick analysis")
    for ticker in ["NVDA","AAPL","TSLA","MSFT","AMD"]:
        if st.button(ticker):
            st.session_state.query = f"Analyze {ticker} for swing trade"

if "messages" not in st.session_state:
    st.session_state.messages = []

for m in st.session_state.messages:
    with st.chat_message(m["role"]):
        st.markdown(m["content"])

query = st.chat_input("Ask about any stock e.g. 'Is NVDA a good buy?'")
if hasattr(st.session_state, 'query'):
    query = st.session_state.query
    del st.session_state.query

if query:
    st.session_state.messages.append({"role":"user","content":query})
    with st.chat_message("user"):
        st.markdown(query)
    with st.chat_message("assistant"):
        with st.spinner("Analyzing..."):
            response = analyze(query)
        st.markdown(response)
    st.session_state.messages.append({"role":"assistant","content":response})