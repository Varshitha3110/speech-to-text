import whisper

model = whisper.load_model("small")  # tiny | base | small | medium

def transcribe_audio(audio_np, sample_rate=16000):
    result = model.transcribe(
        audio_np,
        fp16=False
    )
    return result["text"]
