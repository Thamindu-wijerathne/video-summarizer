import streamlit as st
import os
from main import video_to_summary

def main():
    st.title("video Summarizer AI")

    upload_file = st.file_uploader("Upload a video file", type=["mp4", "mov", "avi", "mkv"])

    if upload_file is not None:
        with open("uploaded_video.mp4", "wb") as f:
            f.write(upload_file.read())

        st.write("Transcribinf and summarizing. This may take a few moments")

        summary_result = video_to_summary(
            video_path="uploaded_video.mp4",
            model_size="base",
            summarizer_model_name="t5-small",
            use_chunking=True
        )

        st.subheader("summary")
        st.write(summary_result)

        if os.path.exists("upload_video.mp4"):
            os.remove("uploaded_video.mp4")
        
if __name__ == "__main__":
    main()
