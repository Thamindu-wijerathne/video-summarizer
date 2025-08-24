import subprocess # subprocess executes shell commands
import whisper  # openAI speech to text transcription
import os



# Extract audio from the video and save 
def extract_audio(video_path: str, audio_path: str = "temp_audio.wav" ) -> str:
    if (os.path.exists(audio_path)):
        os.remove(audio_path)
    
    command = [
        "ffmpeg", # telling tool
        "-i",video_path  ,
        "-q:a", "0" ,  # set audio quality high
        "-map", "a",  # where we need to save file
        audio_path,
        "-y"
    ]

    subprocess.run(command, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)

    return audio_path

        

def transcribe_audio(audio_path: str, model_size: str = "base") -> str:
    model = whisper.load_model(model_size)
    result = model.transcribe(audio_path)
    transcript = result["text"]
    return transcript
