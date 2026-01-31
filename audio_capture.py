import sounddevice as sd
import numpy as np

def record_audio(duration=10, samplerate=16000):
    audio = sd.rec(
        int(duration * samplerate),
        samplerate=samplerate,
        channels=1,
        dtype="float32"
    )
    sd.wait()
    return np.squeeze(audio)
