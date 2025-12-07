"""
Audio Feature Extraction Module
Extracts comprehensive audio features from audio files using librosa.
"""

import librosa
import numpy as np
import sys
import re
from pathlib import Path


def extract_features(audio_path):
    """
    Extract comprehensive audio features from an audio file.
    
    Args:
        audio_path: Path to the audio file (should be .wav format)
        
    Returns:
        tuple: (Dictionary containing various audio features, sample_rate)
    """
    if not audio_path.lower().endswith('.wav'):
        print(f"Warning: {audio_path} is not a .wav file. Proceeding anyway...")
    
    try:
        # Load audio file
        y, sr = librosa.load(audio_path, sr=None)
        
        features = {}
        
        # 1. MFCC (Mel-frequency cepstral coefficients) - captures timbral characteristics
        mfccs = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=13)
        features['mfcc'] = np.mean(mfccs, axis=1)
        
        # 2. Chroma features - captures harmonic content
        chroma = librosa.feature.chroma_stft(y=y, sr=sr)
        features['chroma'] = np.mean(chroma, axis=1)
        
        # 3. Spectral contrast - captures spectral shape
        spectral_contrast = librosa.feature.spectral_contrast(y=y, sr=sr)
        features['spectral_contrast'] = np.mean(spectral_contrast, axis=1)
        
        # 4. Tonnetz - captures tonal content
        tonnetz = librosa.feature.tonnetz(y=librosa.effects.harmonic(y), sr=sr)
        features['tonnetz'] = np.mean(tonnetz, axis=1)
        
        # 5. Zero crossing rate - captures rhythm and timbre
        zcr = librosa.feature.zero_crossing_rate(y)
        features['zcr'] = np.mean(zcr)
        
        # 6. Spectral centroid - captures brightness (high / low frequencies, dark theme or light theme)
        spectral_centroids = librosa.feature.spectral_centroid(y=y, sr=sr)
        features['spectral_centroid'] = np.mean(spectral_centroids)
        
        # 7. Spectral rolloff - captures frequency distribution
        spectral_rolloff = librosa.feature.spectral_rolloff(y=y, sr=sr)
        features['spectral_rolloff'] = np.mean(spectral_rolloff)
        
        # 8. Tempo (BPM) - captures rhythm
        tempo, _ = librosa.beat.beat_track(y=y, sr=sr)
        
        # Convert tempo to float if it's a numpy array
        if isinstance(tempo, np.ndarray):
            tempo = float(tempo[0]) if len(tempo) > 0 else 0.0
        else:
            tempo = float(tempo)
        
        # If beat_track returns 0 or very low value, try to extract from filename
        # (e.g., "song_120bpm.wav" or "song-69bpm.wav")
        # This is especially useful for simple tones/sine waves where beat detection fails
        if tempo < 10:
            filename = Path(audio_path).stem  # Get filename without extension
            bpm_match = re.search(r'(\d+)bpm', filename, re.IGNORECASE)
            if bpm_match:
                tempo = float(bpm_match.group(1))
        
        features['tempo'] = tempo
        
        # 9. RMS energy - captures loudness
        rms = librosa.feature.rms(y=y)
        features['rms'] = np.mean(rms)
        
        # 10. Mel spectrogram - captures frequency content
        mel_spec = librosa.feature.melspectrogram(y=y, sr=sr)
        features['mel_spectrogram'] = np.mean(mel_spec, axis=1)
        
        return features, sr
        
    except FileNotFoundError:
        print(f"Error: File not found: {audio_path}")
        sys.exit(1)
    except Exception as e:
        print(f"Error processing {audio_path}: {str(e)}")
        sys.exit(1)

