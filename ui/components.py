
import streamlit as st
def render_sidebar(settings):
    with st.sidebar:
        st.markdown("# ✨ GenAI Studio")
        st.caption("Automated Content Transformation")
        st.divider()
        st.markdown("**Workspace**")
        st.markdown("- Content Transformer\n- Report Builder\n- Session History")
        st.divider()
        st.markdown("**Runtime**")
        st.write("Demo mode" if settings["demo_mode"] else f"AI provider: {settings['provider']}")
        st.caption("API keys are read from environment variables and are never displayed.")
