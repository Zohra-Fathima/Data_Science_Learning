import streamlit as st
from youtube_analyzer import build_youtube_agent

st.set_page_config(
    page_title="youtube video analyzer",
    layout="centered"
)

st.title("🎬youtube")

@st.cache_resource
def get_agent():
    return build_youtube_agent()

agent=get_agent()

#input box
video=st.text_input("enter youtube link")#str
button=st.button("analyze video")#true/false

if video and button:
    with st.spinner("analyzing video..."):
        response=agent.run(
            f"analyze this video:{video}"
        )

    st.markdown("results are as follows:")
    st.markdown(response.content)