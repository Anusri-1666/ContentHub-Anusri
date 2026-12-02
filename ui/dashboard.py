
import streamlit as st
def render_dashboard():
    st.markdown("""
    <style>
    .stApp{background:#f7f9fc}
    [data-testid="stSidebar"]{background:#14233e}
    [data-testid="stSidebar"] *{color:#eef3ff!important}
    .hero{padding:1.5rem;border-radius:18px;color:white;background:linear-gradient(115deg,#15294b,#315c91);margin-bottom:1rem}
    .hero h1{font-size:2rem;margin:0 0 .4rem}.hero p{color:#dce8f8;margin:0}
    div[data-testid="stMetric"]{background:white;padding:14px;border-radius:12px;border:1px solid #e7ebf2}
    </style>
    <div class="hero"><h1>✨ GenAI Content Transformation</h1><p>Turn documents and raw text into summaries, quizzes, study notes and reports.</p></div>
    """, unsafe_allow_html=True)
    a,b,c=st.columns(3)
    a.metric("Transformation tools","7"); b.metric("Upload formats","TXT + PDF"); c.metric("Export formats","TXT · PDF · DOCX")
