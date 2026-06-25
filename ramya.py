import streamlit as st

st.set_page_config(page_title="AI Resume & Portfolio Builder")

st.title("📄 AI Resume & Portfolio Builder")

name = st.text_input("Enter Your Name")
education = st.text_area("Education")
skills = st.text_area("Skills")
projects = st.text_area("Projects")
certifications = st.text_area("Certifications")
job_role = st.text_input("Target Job Role")

if st.button("Generate Resume & Portfolio"):

    resume = f"""
    RESUME

    Name: {name}

    Education:
    {education}

    Skills:
    {skills}

    Projects:
    {projects}

    Certifications:
    {certifications}

    Target Role:
    {job_role}
    """

    portfolio = f"""
    PORTFOLIO SUMMARY

    Hello, I am {name}.

    I have completed {education}.

    My skills include:
    {skills}

    Projects:
    {projects}

    Certifications:
    {certifications}

    I am interested in working as a {job_role}.
    """

    score = 85

    st.success("Generation Completed")

    st.subheader("Resume")
    st.text(resume)

    st.subheader("Portfolio")
    st.text(portfolio)

    st.subheader("Resume Score")
    st.write(f"{score}/100")

    if score < 70:
        st.warning("Add more projects and certifications.")
    else:
        st.success("Good Resume Profile")

st.markdown("---")
st.caption("Developed using Python & Streamlit")