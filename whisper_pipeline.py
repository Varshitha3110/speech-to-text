from audio_capture import record_audio
from whisper_engine import transcribe_audio

def start_whisper_transcription():
    audio = record_audio(duration=10)
    text = transcribe_audio(audio)
    return text
