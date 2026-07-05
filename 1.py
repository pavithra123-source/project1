import streamlit as st
import time
import random

# -----------------------
# Page Config
# -----------------------
st.set_page_config(
    page_title="Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

# -----------------------
# Header
# -----------------------
st.title("📄 AI Resume Analyzer")
st.caption("A simple Streamlit app for hackathons")

st.divider()

# -----------------------
# Sidebar
# -----------------------
with st.sidebar:
    st.header("Settings")

    role = st.selectbox(
        "Target Role",
        [
            "Software Engineer",
            "Data Scientist",
            "AI Engineer",
            "Frontend Developer",
            "Backend Developer"
        ]
    )

    experience = st.slider(
        "Years of Experience",
        0,
        10,
        2
    )

    st.info("These settings don't affect the result yet.")

# -----------------------
# Layout
# -----------------------
left, right = st.columns(2)

# -----------------------
# Left Column
# -----------------------
with left:

    st.subheader("Upload Resume")

    resume = st.file_uploader(
        "Choose your resume",
        type=["pdf"]
    )

    if resume:
        st.success("Resume uploaded!")
        st.write("Filename:", resume.name)

# -----------------------
# Right Column
# -----------------------
with right:

    st.subheader("Job Description")

    job_description = st.text_area(
        "Paste the job description here",
        height=250
    )

# -----------------------
# Analyze Button
# -----------------------
st.divider()

if st.button("🚀 Analyze Resume", use_container_width=True):

    if resume is None:
        st.error("Please upload a resume.")
        st.stop()

    if job_description.strip() == "":
        st.error("Please enter a job description.")
        st.stop()

    with st.spinner("Analyzing Resume..."):

        progress = st.progress(0)

        for i in range(101):
            time.sleep(0.1)
            progress.progress(i)
        score = random.randint(70, 95)
    st.success("Analysis Complete!")

    st.divider()

    metric1, metric2, metric3 = st.columns(3)

    metric1.metric(
        "Match Score",
        f"{score}%"
    )

    metric2.metric(
        "Experience",
        f"{experience} yrs"
    )

    metric3.metric(
        "Missing Skills",
        "3"
    )

    st.subheader("Missing Skills")

    st.markdown("""
- Docker
- Kubernetes
- AWS
""")

    st.subheader("Strengths")

    st.markdown("""
✅ Good Python knowledge

✅ Strong project experience

✅ Clean resume formatting
""")

    st.subheader("Suggestions")

    st.markdown("""
1. Add measurable achievements.

2. Mention cloud technologies.

3. Highlight teamwork experience.

4. Add links to GitHub and LinkedIn.
""")

    st.balloons()

# -----------------------
# Footer
# -----------------------
st.divider()

st.caption("Built with ❤️ using Streamlit")