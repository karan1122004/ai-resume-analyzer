import streamlit as st
from utils.api import login, register, upload_resume

def render_sidebar():
    st.sidebar.title("Navigation")
    
    if "token" not in st.session_state:
        st.session_state.token = None
        
    if st.session_state.token is None:
        auth_type = st.sidebar.radio("Authentication", ["Login", "Register"])
        
        if auth_type == "Login":
            st.sidebar.subheader("Login")
            email = st.sidebar.text_input("Email")
            password = st.sidebar.text_input("Password", type="password")
            if st.sidebar.button("Login"):
                resp = login(email, password)
                if resp.status_code == 200:
                    st.session_state.token = resp.json().get("access_token")
                    st.sidebar.success("Logged in successfully!")
                    st.rerun()
                else:
                    st.sidebar.error("Invalid credentials.")
                    
        else:
            st.sidebar.subheader("Register")
            name = st.sidebar.text_input("Full Name")
            email = st.sidebar.text_input("Email", key="reg_email")
            password = st.sidebar.text_input("Password", type="password", key="reg_pass")
            if st.sidebar.button("Register"):
                resp = register(name, email, password)
                if resp.status_code == 200:
                    st.sidebar.success("Registered successfully! Please login.")
                else:
                    st.sidebar.error(resp.json().get("detail", "Error registering"))
    else:
        st.sidebar.success("You are logged in.")
        if st.sidebar.button("Logout"):
            st.session_state.token = None
            st.rerun()
            
        st.sidebar.markdown("---")
        st.sidebar.subheader("Upload Resume")
        uploaded_file = st.sidebar.file_uploader("Choose a PDF file", type=["pdf"])
        if uploaded_file is not None:
            if st.sidebar.button("Upload"):
                with st.spinner("Uploading & Analysing..."):
                    resp = upload_resume(st.session_state.token, uploaded_file.read(), uploaded_file.name)
                    if resp.status_code == 200:
                        st.sidebar.success("Uploaded successfully!")
                        st.rerun()
                    else:
                        st.sidebar.error("Upload failed.")
