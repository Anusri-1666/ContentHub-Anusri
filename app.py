
import streamlit as st
from core.config import APP_NAME, get_settings
from core.file_processor import extract_text
from core.integration import transform_content, create_report, build_downloads
from ui.dashboard import render_dashboard
from ui.components import render_sidebar

st.set_page_config(page_title=APP_NAME, page_icon="✨", layout="wide")
settings = get_settings()
if "history" not in st.session_state: st.session_state.history = []
render_sidebar(settings)
render_dashboard()
st.markdown("## Transform your content")
st.caption("Paste text or upload a TXT/PDF document, choose a task, and generate useful learning materials.")
left, right = st.columns(2, gap="large")
with left:
    st.markdown("### 1. Add source content")
    uploaded = st.file_uploader("Upload a TXT or PDF file", type=["txt", "pdf"])
    pasted = st.text_area("Or paste your text here", height=260, placeholder="Paste an article, lesson, notes, or document...")
    source_text, source_name = pasted.strip(), "Pasted text"
    if uploaded:
        try:
            extracted = extract_text(uploaded)
            if extracted.strip():
                source_text, source_name = extracted, uploaded.name
                st.success(f"Extracted text from {uploaded.name}")
            else: st.warning("No readable text found. Try another file or paste content.")
        except Exception as exc: st.error(f"File extraction failed: {exc}")
    st.caption(f"Current source: {source_name} · {len(source_text):,} characters")
with right:
    st.markdown("### 2. Choose transformation")
    labels = {"Summary":"summary","Quiz":"quiz","Question & Answer":"qa","Study Notes":"notes","Simplify Content":"simplify","Key Points":"key_points","Structured Report":"report"}
    label = st.selectbox("Transformation type", list(labels))
    task = labels[label]
    length = st.selectbox("Summary length", ["Short","Medium","Detailed"], disabled=task!="summary")
    difficulty = st.selectbox("Quiz difficulty", ["Easy","Medium","Hard"], disabled=task!="quiz")
    count = st.slider("Number of questions", 3, 10, 5, disabled=task not in ("quiz","qa"))
    report_type = st.selectbox("Report template", ["General","Study","Educational"], disabled=task!="report")
    generate = st.button("✨ Generate content", type="primary", use_container_width=True)
if generate:
    if not source_text: st.error("Please paste text or upload a readable TXT/PDF file.")
    elif len(source_text) < 30: st.error("Please provide at least 30 characters.")
    else:
        try:
            with st.spinner("Processing your content..."):
                opts = {"length":length,"difficulty":difficulty,"count":count,"report_type":report_type}
                result = transform_content(source_text, task, opts)
                if task == "report": result = create_report(source_text, result, report_type)
                downloads = build_downloads(result, label)
                st.session_state.history.insert(0, {"task":label,"source":source_name,"result":result,"downloads":downloads})
            st.success("Content generated successfully.")
            st.markdown("## Generated output")
            st.markdown(result)
            st.markdown("### Download your result")
            cols = st.columns(len(downloads))
            for col, (fmt, item) in zip(cols, downloads.items()):
                col.download_button(f"Download {fmt}", item["data"], file_name=item["filename"], mime=item["mime"], use_container_width=True)
        except Exception as exc:
            st.error(f"Processing failed: {exc}")
            st.info("Check your AI configuration or use demo mode.")
st.divider()
st.markdown("## Recent session history")
if not st.session_state.history: st.info("Generated results appear here during this session.")
for i, item in enumerate(st.session_state.history):
    with st.expander(f"{item['task']} · {item['source']} · Result {i+1}"):
        st.markdown(item["result"])
        for fmt, data in item["downloads"].items():
            st.download_button(f"Download {fmt}", data["data"], file_name=data["filename"], mime=data["mime"], key=f"hist_{i}_{fmt}")
