import streamlit as st
st.set_page_config(page_title="AI Resume Analyzer", layout="wide")

from components.sidebar import render_sidebar
from components.dashboard import show_dashboard

def main():
    st.title("🚀 Enterprise AI Resume Analyzer & Job Recommender")
    st.markdown("Welcome to the AI-powered platform tailored to accelerate your career.")
    
    render_sidebar()
    
    if st.session_state.get("token"):
        show_dashboard()
    else:
        st.info("Please login or register from the sidebar to access the platform.")
        
        st.markdown("""
        ### Features
        - 📄 **Resume Parsing:** Extract skills in seconds.
        - 🎯 **ATS Compatibility:** See how your resume matches job descriptions.
        - 💼 **Job Recommendations:** AI-powered suggestions tailored to your profile.
        """)

if __name__ == "__main__":
    main()
