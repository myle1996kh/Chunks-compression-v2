"""
FEATURE EXTRACTOR
Extract all audio features for analysis
"""

import librosa
import numpy as np
from typing import Dict, Optional, Tuple


def extract_all_features(y: np.ndarray, sr: int) -> Dict:
    """
    Extract all features from audio
    
    Args:
        y: Audio signal
        sr: Sample rate
    
    Returns:
        Dictionary with all features
    """
    features = {}
    
    # Basic info
    features['duration'] = librosa.get_duration(y=y, sr=sr)
    
    # Time-domain features
    features.update(extract_time_features(y, sr))
    
    # Frequency-domain features
    features.update(extract_frequency_features(y, sr))
    
    # Spectral features
    features.update(extract_spectral_features(y, sr))
    
    # Temporal features
    features.update(extract_temporal_features(y, sr))
    
    # Articulation features
    features.update(extract_articulation_features(y, sr))
    
    # Attack pattern features
    features.update(extract_attack_features(y, sr))
    
    return features


def extract_time_features(y: np.ndarray, sr: int) -> Dict:
    """Extract time-domain features"""
    
    # RMS Energy
    rms = librosa.feature.rms(y=y)[0]
    rms_db = librosa.amplitude_to_db(rms + 1e-10, ref=np.max)
    
    # Dynamic Range
    rms_db_valid = rms_db[rms_db > -60]
    if len(rms_db_valid) > 2:
        dynamic_range = np.max(rms_db_valid) - np.min(rms_db_valid)
    else:
        dynamic_range = np.max(rms_db) - np.min(rms_db)
    
    # Crest Factor
    peak = np.max(np.abs(y))
    rms_val = np.sqrt(np.mean(y**2))
    crest_factor = 20 * np.log10(peak / (rms_val + 1e-10))
    
    # Zero Crossing Rate
    zcr = librosa.feature.zero_crossing_rate(y)[0]
    
    return {
        'rms': rms,
        'rms_mean': float(np.mean(rms)),
        'rms_std': float(np.std(rms)),
        'rms_db': rms_db,
        'dynamic_range': float(dynamic_range),
        'crest_factor': float(crest_factor),
        'peak_amplitude': float(peak),
        'zcr': zcr,
        'zcr_mean': float(np.mean(zcr)),
        'zcr_std': float(np.std(zcr))
    }


def extract_frequency_features(y: np.ndarray, sr: int) -> Dict:
    """Extract frequency-domain features (pitch)"""
    
    # Check minimum length
    if len(y) < sr * 0.1:  # Less than 100ms
        return {
            'f0': np.array([]),
            'f0_mean': 0.0,
            'f0_std': 0.0,
            'f0_min': 0.0,
            'f0_max': 0.0,
            'f0_range': 0.0,
            'voiced_ratio': 0.0,
            'harmonic_ratio': 0.0
        }
    
    # Pitch (F0) using pyin
    try:
        f0, voiced_flag, voiced_probs = librosa.pyin(y, fmin=50, fmax=500, sr=sr)
        f0_valid = f0[~np.isnan(f0)]
        
        if len(f0_valid) > 0:
            f0_mean = float(np.mean(f0_valid))
            f0_std = float(np.std(f0_valid))
            f0_min = float(np.min(f0_valid))
            f0_max = float(np.max(f0_valid))
            f0_range = f0_max - f0_min
            voiced_ratio = len(f0_valid) / len(f0)
        else:
            f0_mean = f0_std = f0_min = f0_max = f0_range = 0.0
            voiced_ratio = 0.0
    except:
        f0 = np.array([])
        f0_mean = f0_std = f0_min = f0_max = f0_range = 0.0
        voiced_ratio = 0.0
    
    # Harmonic/Percussive separation
    try:
        harmonic, percussive = librosa.effects.hpss(y)
        harmonic_ratio = np.sum(harmonic**2) / (np.sum(y**2) + 1e-10)
    except:
        harmonic_ratio = 0.0
    
    return {
        'f0': f0 if isinstance(f0, np.ndarray) else np.array([]),
        'f0_mean': f0_mean,
        'f0_std': f0_std,
        'f0_min': f0_min,
        'f0_max': f0_max,
        'f0_range': f0_range,
        'voiced_ratio': float(voiced_ratio),
        'harmonic_ratio': float(harmonic_ratio)
    }


def extract_spectral_features(y: np.ndarray, sr: int) -> Dict:
    """Extract spectral features"""
    
    # Check minimum length
    if len(y) < sr * 0.05:  # Less than 50ms
        return {
            'spectral_centroid': np.array([]),
            'spectral_centroid_mean': 0.0,
            'spectral_centroid_std': 0.0,
            'spectral_bandwidth': np.array([]),
            'spectral_bandwidth_mean': 0.0,
            'spectral_rolloff': np.array([]),
            'spectral_rolloff_mean': 0.0,
            'spectral_flatness': np.array([]),
            'spectral_flatness_mean': 0.0,
            'spectral_contrast': np.array([]),
            'spectral_contrast_mean': 0.0,
            'mfcc': np.array([]),
            'mel_spectrogram': np.array([])
        }
    
    try:
        # Spectral Centroid
        centroid = librosa.feature.spectral_centroid(y=y, sr=sr)[0]
        
        # Spectral Bandwidth
        bandwidth = librosa.feature.spectral_bandwidth(y=y, sr=sr)[0]
        
        # Spectral Rolloff
        rolloff = librosa.feature.spectral_rolloff(y=y, sr=sr, roll_percent=0.85)[0]
        
        # Spectral Flatness
        flatness = librosa.feature.spectral_flatness(y=y)[0]
        
        # Spectral Contrast - need enough frames
        n_fft = 2048
        if len(y) >= n_fft:
            contrast = librosa.feature.spectral_contrast(y=y, sr=sr)
        else:
            # Use smaller n_fft for short audio
            n_fft_small = min(512, len(y) // 2 * 2)  # Even number
            if n_fft_small >= 64:
                contrast = librosa.feature.spectral_contrast(y=y, sr=sr, n_fft=n_fft_small)
            else:
                contrast = np.array([[0.0]])
        
        # MFCC
        mfcc = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=13)
        
        # Mel Spectrogram
        mel = librosa.feature.melspectrogram(y=y, sr=sr, n_mels=128)
        mel_db = librosa.power_to_db(mel, ref=np.max)
        
        return {
            'spectral_centroid': centroid,
            'spectral_centroid_mean': float(np.mean(centroid)),
            'spectral_centroid_std': float(np.std(centroid)),
            'spectral_bandwidth': bandwidth,
            'spectral_bandwidth_mean': float(np.mean(bandwidth)),
            'spectral_rolloff': rolloff,
            'spectral_rolloff_mean': float(np.mean(rolloff)),
            'spectral_flatness': flatness,
            'spectral_flatness_mean': float(np.mean(flatness)),
            'spectral_contrast': contrast,
            'spectral_contrast_mean': float(np.mean(contrast)),
            'mfcc': mfcc,
            'mel_spectrogram': mel_db
        }
    except Exception as e:
        return {
            'spectral_centroid': np.array([]),
            'spectral_centroid_mean': 0.0,
            'spectral_centroid_std': 0.0,
            'spectral_bandwidth': np.array([]),
            'spectral_bandwidth_mean': 0.0,
            'spectral_rolloff': np.array([]),
            'spectral_rolloff_mean': 0.0,
            'spectral_flatness': np.array([]),
            'spectral_flatness_mean': 0.0,
            'spectral_contrast': np.array([]),
            'spectral_contrast_mean': 0.0,
            'mfcc': np.array([]),
            'mel_spectrogram': np.array([])
        }


def extract_temporal_features(y: np.ndarray, sr: int) -> Dict:
    """Extract temporal features (tempo, onsets)"""
    
    duration = librosa.get_duration(y=y, sr=sr)
    
    # Check minimum length for tempo detection
    if len(y) < sr * 0.5:  # Less than 0.5 seconds
        return {
            'tempo': 0.0,
            'beats': np.array([]),
            'onset_times': np.array([]),
            'onset_rate': 0.0,
            'num_onsets': 0,
            'onset_intervals': np.array([]),
            'avg_onset_interval': 0.0,
            'onset_envelope': np.array([])
        }
    
    # Tempo
    try:
        tempo, beats = librosa.beat.beat_track(y=y, sr=sr)
        tempo_value = float(tempo[0]) if hasattr(tempo, '__iter__') else float(tempo)
    except:
        tempo_value = 0.0
        beats = np.array([])
    
    # Onset detection
    try:
        onset_env = librosa.onset.onset_strength(y=y, sr=sr)
        onsets = librosa.onset.onset_detect(y=y, sr=sr)
        onset_times = librosa.frames_to_time(onsets, sr=sr)
    except:
        onset_env = np.array([])
        onset_times = np.array([])
    
    onset_rate = len(onset_times) / duration if duration > 0 else 0
    
    # Onset intervals
    if len(onset_times) > 1:
        onset_intervals = np.diff(onset_times)
        avg_onset_interval = float(np.mean(onset_intervals))
    else:
        onset_intervals = np.array([])
        avg_onset_interval = 0.0
    
    return {
        'tempo': tempo_value,
        'beats': beats,
        'onset_times': onset_times,
        'onset_rate': float(onset_rate),
        'num_onsets': len(onset_times),
        'onset_intervals': onset_intervals,
        'avg_onset_interval': avg_onset_interval,
        'onset_envelope': onset_env
    }


def extract_articulation_features(y: np.ndarray, sr: int) -> Dict:
    """Extract articulation clarity features"""
    
    # Check minimum length
    min_samples = sr * 0.1  # At least 100ms
    if len(y) < min_samples:
        return {
            'spectral_clarity': 0.0,
            'hnr': 0.0,
            'formant_stability': 0.0,
            'articulation_score': 0
        }
    
    # STFT for spectral analysis
    stft = np.abs(librosa.stft(y))
    freqs = librosa.fft_frequencies(sr=sr)
    
    # Speech band energy (300-3400 Hz)
    speech_band = (freqs >= 300) & (freqs <= 3400)
    total_energy = np.sum(stft**2)
    speech_energy = np.sum(stft[speech_band]**2)
    spectral_clarity = speech_energy / (total_energy + 1e-10)
    
    # HNR (Harmonic-to-Noise Ratio)
    harmonic, percussive = librosa.effects.hpss(y)
    hnr = 10 * np.log10(np.sum(harmonic**2) / (np.sum(percussive**2) + 1e-10))
    
    # Spectral Contrast for formant distinction
    contrast = librosa.feature.spectral_contrast(y=y, sr=sr)
    avg_contrast = float(np.mean(contrast))
    
    # ZCR variability (consonant detection)
    zcr = librosa.feature.zero_crossing_rate(y)[0]
    zcr_std = float(np.std(zcr))
    
    # Formant stability (using MFCC delta)
    # Need enough frames for delta calculation (width=9 requires at least 9 frames)
    mfcc = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=13)
    if mfcc.shape[1] >= 9:
        mfcc_delta = librosa.feature.delta(mfcc)
        formant_stability = 1 / (np.mean(np.abs(mfcc_delta[1:4])) + 0.1)
    else:
        # For very short audio, use simpler stability measure
        formant_stability = 1 / (np.std(mfcc[1:4]) + 0.1)
    
    # Calculate articulation score
    score = 0
    if spectral_clarity > 0.7:
        score += 25
    elif spectral_clarity > 0.5:
        score += 15
    else:
        score += 5
    
    if hnr > 15:
        score += 25
    elif hnr > 8:
        score += 15
    else:
        score += 5
    
    if avg_contrast > 25:
        score += 25
    elif avg_contrast > 18:
        score += 15
    else:
        score += 5
    
    if zcr_std > 0.03:
        score += 25
    elif zcr_std > 0.015:
        score += 15
    else:
        score += 5
    
    return {
        'spectral_clarity': float(spectral_clarity),
        'hnr': float(hnr),
        'formant_stability': float(formant_stability),
        'articulation_score': score
    }


def extract_attack_features(y: np.ndarray, sr: int) -> Dict:
    """Extract attack pattern features (onset behavior)"""
    
    n = len(y)
    if n < 100:
        return {
            'rms_start': 0, 'rms_mid': 0, 'rms_end': 0,
            'attack_type': 'unknown', 'envelope': [],
            'compression_signs': 0, 'natural_signs': 0
        }
    
    # Split into portions
    start_portion = y[:int(n*0.2)]
    mid_portion = y[int(n*0.2):int(n*0.8)]
    end_portion = y[int(n*0.8):]
    
    rms_start = float(np.sqrt(np.mean(start_portion**2)))
    rms_mid = float(np.sqrt(np.mean(mid_portion**2)))
    rms_end = float(np.sqrt(np.mean(end_portion**2)))
    
    # Envelope (10 segments)
    segments = 10
    seg_len = n // segments
    envelope = []
    for i in range(segments):
        seg = y[i*seg_len:(i+1)*seg_len]
        envelope.append(float(np.sqrt(np.mean(seg**2))))
    envelope = np.array(envelope)
    envelope_norm = envelope / (np.max(envelope) + 1e-10)
    envelope_std = float(np.std(envelope_norm))
    
    # Determine attack type
    if rms_start < rms_mid * 0.5 and rms_end > rms_mid * 0.8:
        attack_type = 'soft_start'
    elif rms_start > rms_mid * 0.8 and rms_end < rms_mid * 0.6:
        attack_type = 'strong_start'
    elif rms_start > rms_mid * 0.7 and rms_end > rms_mid * 0.7:
        attack_type = 'flat'
    else:
        attack_type = 'variable'
    
    # Count compression signs
    compression_signs = 0
    if rms_start < rms_mid * 0.5:
        compression_signs += 1
    if rms_end > rms_mid * 0.9:
        compression_signs += 1
    if envelope_std < 0.15:
        compression_signs += 1
    if len(envelope_norm) >= 3 and envelope_norm[0] < envelope_norm[1] < envelope_norm[2]:
        compression_signs += 1
    
    # Count natural signs
    natural_signs = 0
    if rms_start > rms_mid * 0.7:
        natural_signs += 1
    if rms_end < rms_mid * 0.7:
        natural_signs += 1
    if envelope_std > 0.2:
        natural_signs += 1
    
    return {
        'rms_start': rms_start,
        'rms_mid': rms_mid,
        'rms_end': rms_end,
        'attack_type': attack_type,
        'envelope': envelope_norm.tolist(),
        'envelope_std': envelope_std,
        'compression_signs': compression_signs,
        'natural_signs': natural_signs
    }


def extract_chunk_features(chunk_audio: np.ndarray, sr: int) -> Dict:
    """Extract features for a single chunk"""
    return extract_all_features(chunk_audio, sr)