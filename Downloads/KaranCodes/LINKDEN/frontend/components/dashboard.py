import streamlit as st
import pandas as pd
import plotly.express as px
from utils.api import get_resumes, get_job_recommendations, check_ats_score

def show_dashboard():
    st.header("Dashboard Analytics")
    
    token = st.session_state.get("token")
    if not token:
        st.warning("Please log in to view the dashboard.")
        return
        
    resumes_resp = get_resumes(token)
    if resumes_resp.status_code != 200:
        st.error("Error fetching resumes")
        return
        
    resumes = resumes_resp.json()
    if not resumes:
        st.info("You haven't uploaded any resumes yet.")
        return
        
    st.subheader("Your Resumes")
    resume_options = {f"{r['filename']} ({r['id'][:8]})": r['id'] for r in resumes}
    selected_resume_name = st.selectbox("Select a resume", list(resume_options.keys()))
    selected_resume_id = resume_options[selected_resume_name]
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Extracted Skills")
        selected_resume_data = next((r for r in resumes if r['id'] == selected_resume_id), None)
        if selected_resume_data and selected_resume_data.get('extracted_skills'):
            skills = selected_resume_data['extracted_skills']
            st.write(", ".join(skills))
            
            # Simple chart just to show we can use Plotly
            df = pd.DataFrame({"Skill": skills, "Count": [1]*len(skills)})
            fig = px.pie(df, names='Skill', title='Skill Distribution')
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.write("No skills extracted.")
            
    with col2:
        st.subheader("ATS Compatibility")
        jd_input = st.text_area("Paste a Job Description here to get ATS score:")
        if st.button("Calculate ATS Score"):
            if jd_input:
                with st.spinner("Calculating..."):
                    ats_resp = check_ats_score(token, selected_resume_id, jd_input)
                    if ats_resp.status_code == 200:
                        data = ats_resp.json()
                        score = data.get("score", 0)
                        
                        # Show gauge chart
                        fig2 = px.pie(values=[score, 100-score], names=['Matched', 'Missing'], hole=.7, title=f"ATS Score: {score}%")
                        st.plotly_chart(fig2, use_container_width=True)
                        
                        st.success(f"Matched Skills: {', '.join(data.get('matched_skills', []))}")
                        st.error(f"Missing Skills: {', '.join(data.get('missing_skills', []))}")
                    else:
                        st.error("Error calculating ATS.")
                        
    st.markdown("---")
    st.subheader("Recommended Jobs")
    if st.button("Get Job Recommendations"):
        with st.spinner("Finding best matches..."):
            jobs_resp = get_job_recommendations(token, selected_resume_id)
            if jobs_resp.status_code == 200:
                jobs = jobs_resp.json()
                if jobs:
                    for job in jobs:
                        with st.expander(f"{job['title']} at {job['company']} (Match: {job['similarity_score']}%)"):
                            st.write(job['description'])
                else:
                    st.write("No recommendations right now.")
            else:
                st.error("Error fetching jobs.")
