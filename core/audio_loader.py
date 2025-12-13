"""
AUDIO LOADER
Load and preprocess audio files
"""

import librosa
import numpy as np
import tempfile
import os
from typing import Tuple, Optional
import soundfile as sf


def load_audio(file_path: str, sr: Optional[int] = None) -> Tuple[np.ndarray, int]:
    """
    Load audio file
    
    Args:
        file_path: Path to audio file
        sr: Target sample rate (None = original)
    
    Returns:
        y: Audio signal
        sr: Sample rate
    """
    y, sr = librosa.load(file_path, sr=sr)
    return y, sr


def load_from_bytes(audio_bytes: bytes, file_extension: str = 'wav') -> Tuple[np.ndarray, int]:
    """
    Load audio from bytes (for uploaded files)
    
    Args:
        audio_bytes: Audio data as bytes
        file_extension: File extension (wav, mp3, etc.)
    
    Returns:
        y: Audio signal
        sr: Sample rate
    """
    with tempfile.NamedTemporaryFile(suffix=f'.{file_extension}', delete=False) as tmp:
        tmp.write(audio_bytes)
        tmp_path = tmp.name
    
    try:
        y, sr = librosa.load(tmp_path, sr=None)
    finally:
        os.unlink(tmp_path)
    
    return y, sr


def get_audio_info(y: np.ndarray, sr: int) -> dict:
    """
    Get basic audio information
    
    Args:
        y: Audio signal
        sr: Sample rate
    
    Returns:
        dict with audio info
    """
    duration = librosa.get_duration(y=y, sr=sr)
    
    return {
        'duration': duration,
        'sample_rate': sr,
        'num_samples': len(y),
        'channels': 1 if y.ndim == 1 else y.shape[0]
    }


def split_into_chunks(y: np.ndarray, sr: int, 
                      top_db: int = 25, 
                      min_duration: float = 0.1) -> list:
    """
    Split audio into chunks based on silence
    
    Args:
        y: Audio signal
        sr: Sample rate
        top_db: Threshold below max to consider silence
        min_duration: Minimum chunk duration in seconds
    
    Returns:
        List of (start_sample, end_sample, chunk_audio) tuples
    """
    intervals = librosa.effects.split(y, top_db=top_db)
    min_samples = int(min_duration * sr)
    
    chunks = []
    for start, end in intervals:
        if (end - start) >= min_samples:
            chunks.append({
                'start_sample': start,
                'end_sample': end,
                'start_time': start / sr,
                'end_time': end / sr,
                'duration': (end - start) / sr,
                'audio': y[start:end]
            })
    
    return chunks


def get_pauses(y: np.ndarray, sr: int, 
               top_db: int = 25, 
               min_pause_ms: int = 80) -> list:
    """
    Detect pauses between speech segments
    
    Args:
        y: Audio signal
        sr: Sample rate
        top_db: Silence threshold
        min_pause_ms: Minimum pause duration in milliseconds
    
    Returns:
        List of pause info dicts
    """
    intervals = librosa.effects.split(y, top_db=top_db)
    min_pause_samples = int(min_pause_ms * sr / 1000)
    
    pauses = []
    for i in range(len(intervals) - 1):
        pause_start = intervals[i][1]
        pause_end = intervals[i+1][0]
        pause_duration = pause_end - pause_start
        
        if pause_duration >= min_pause_samples:
            pauses.append({
                'after_chunk': i + 1,
                'start_time': pause_start / sr,
                'end_time': pause_end / sr,
                'duration': pause_duration / sr,
                'duration_ms': pause_duration * 1000 / sr
            })
    
    return pauses


def normalize_audio(y: np.ndarray) -> np.ndarray:
    """
    Normalize audio to [-1, 1] range
    """
    max_val = np.max(np.abs(y))
    if max_val > 0:
        return y / max_val
    return y


def split_into_chunks_v2(y: np.ndarray, sr: int, 
                         top_db: int = 25, 
                         min_duration: float = 0.1) -> list:
    """
    Split audio into chunks based on silence (v2 - with custom parameters)
    
    Args:
        y: Audio signal
        sr: Sample rate
        top_db: Threshold below max to consider silence
        min_duration: Minimum chunk duration in seconds
    
    Returns:
        List of chunk dicts
    """
    intervals = librosa.effects.split(y, top_db=top_db)
    min_samples = int(min_duration * sr)
    
    chunks = []
    for start, end in intervals:
        if (end - start) >= min_samples:
            chunks.append({
                'start_sample': start,
                'end_sample': end,
                'start_time': start / sr,
                'end_time': end / sr,
                'duration': (end - start) / sr,
                'audio': y[start:end]
            })
    
    return chunks
