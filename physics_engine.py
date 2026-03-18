import librosa
import librosa.display
import matplotlib.pyplot as plt
import numpy as np
import io
import tempfile
import os

def generate_spectrogram(audio_bytes: bytes) -> io.BytesIO:
    
    with tempfile.NamedTemporaryFile(delete=False, suffix='.wav') as temp_audio:
        temp_audio.write(audio_bytes)
        temp_file_path = temp_audio.name
    try:
        y, sr = librosa.load(temp_file_path, sr=22050)

        S = librosa.feature.melspectrogram(y=y, sr=sr, n_mels=128, fmax=11000)
        S_dB = librosa.power_to_db(S, ref=np.max)
        
        plt.figure(figsize=(10, 4))
        librosa.display.specshow(S_dB, sr=sr, fmax=11000)
        plt.axis('off')
        
        buf = io.BytesIO()
        plt.savefig(buf, format='png', bbox_inches='tight', pad_inches=0)
        buf.seek(0)
        plt.close()
        
        return buf
    finally:
        if os.path.exists(temp_file_path):
            os.remove(temp_file_path)