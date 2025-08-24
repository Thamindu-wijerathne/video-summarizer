import os
from transcriber import extract_audio, transcribe_audio
from summarizer import summarize_text
from utils import chunk_summarize

def video_to_summary(
    video_path: str,
    model_size: str = "base",
    summarizer_model_name: str = "t5-small",
    use_chunking: bool = False
) -> str:
    
    # 1 extract audio
    audio_path = "temp_audio.wav"
    extract_audio(video_path, audio_path)

    # transcribe audio
    transcipt = transcribe_audio(audio_path, model_size=model_size)

    # summarizing transcript
    if use_chunking:
        final_summary = chunk_summarize(
            text=transcipt,
            summarize_func=lambda txt: summarize_text(
                txt, model_name=summarizer_model_name
            ),
            max_chunk_size=2000
        )
    else: 
        final_summary = summarize_text(
            transcipt,
            model_name=summarizer_model_name
        )

    if os.path.exists(audio_path):
        os.remove(audio_path)

    return final_summary


if __name__ == "__main__":
    video_file = "example_video.mp4"
    summary_output = video_to_summary(
        video_file,
        model_size="base",
        use_chunking=True
    )
    print("=== FINAL SUMMARY ===")
    print(summary_output)
