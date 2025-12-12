"""
THRESHOLDS FOR AUDIO CLASSIFICATION
Ngưỡng phân loại âm thanh
"""

# =============================================================================
# COMPRESSION (NÉN ÂM)
# =============================================================================
COMPRESSION = {
    'dynamic_range': {
        'heavily_compressed': 6,    # < 6 dB
        'moderately_compressed': 12, # 6-12 dB
        'lightly_compressed': 20,    # 12-20 dB
        # > 20 dB = natural
    },
    'crest_factor': {
        'compressed': 10,    # < 10 dB (for short chunks)
        'uncertain': 14,     # 10-14 dB
        # > 14 dB = natural
    }
}

# =============================================================================
# SPEED (TỐC ĐỘ NÓI)
# =============================================================================
SPEED = {
    'onset_rate': {
        'very_slow': 2.5,   # < 2.5 /s
        'slow': 4,          # 2.5-4 /s
        'normal': 6,        # 4-6 /s
        # > 6 /s = fast
    }
}

# =============================================================================
# PITCH VARIATION (BIẾN THIÊN CAO ĐỘ)
# =============================================================================
PITCH = {
    'f0_std': {
        'very_monotone': 8,   # < 8 Hz
        'monotone': 20,       # 8-20 Hz
        'normal': 40,         # 20-40 Hz
        # > 40 Hz = very expressive
    },
    'f0_level': {
        'low_male': 120,      # < 120 Hz
        'mid': 165,           # 120-165 Hz
        'high_female': 200,   # 165-200 Hz
        # > 200 Hz = very high
    }
}

# =============================================================================
# LOUDNESS (ÂM LƯỢNG)
# =============================================================================
LOUDNESS = {
    'rms': {
        'very_quiet': 0.02,   # < 0.02
        'quiet': 0.03,        # 0.02-0.03
        'normal': 0.08,       # 0.03-0.08
        'loud': 0.12,         # 0.08-0.12
        # > 0.12 = very loud
    }
}

# =============================================================================
# ARTICULATION CLARITY (ĐỘ RÕ ÂM)
# =============================================================================
ARTICULATION = {
    'spectral_clarity': {
        'unclear': 0.5,       # < 50%
        'average': 0.7,       # 50-70%
        # > 70% = clear
    },
    'hnr': {
        'noisy': 8,           # < 8 dB
        'average': 15,        # 8-15 dB
        # > 15 dB = clear
    },
    'spectral_contrast': {
        'low': 18,            # < 18 dB
        'medium': 25,         # 18-25 dB
        # > 25 dB = high
    },
    'zcr_variability': {
        'low': 0.015,         # < 0.015
        'medium': 0.03,       # 0.015-0.03
        # > 0.03 = high (clear consonants)
    }
}

# =============================================================================
# PAUSE PATTERN (NGẮT NGHỈ)
# =============================================================================
PAUSE = {
    'ratio': {
        'continuous': 0.1,    # < 10%
        'normal': 0.3,        # 10-30%
        # > 30% = many pauses
    },
    'duration_ms': {
        'short': 300,         # < 300 ms
        'medium': 800,        # 300-800 ms
        # > 800 ms = long pause
    }
}

# =============================================================================
# ATTACK PATTERN (MẪU TẤN CÔNG)
# =============================================================================
ATTACK = {
    'soft_start_ratio': 0.5,    # RMS start < 50% RMS mid
    'strong_end_ratio': 0.9,    # RMS end > 90% RMS mid
    'strong_start_ratio': 0.7,  # RMS start > 70% RMS mid
    'natural_fade_ratio': 0.7,  # RMS end < 70% RMS mid
    'flat_envelope_std': 0.15,  # envelope std < 0.15
}

# =============================================================================
# EMOTION INDICATORS (CHỈ SỐ CẢM XÚC)
# =============================================================================
EMOTION = {
    'happy_excited': {
        'f0_min': 160,
        'onset_rate_min': 5,
        'rms_min': 0.06
    },
    'sad_tired': {
        'f0_max': 130,
        'onset_rate_max': 3,
        'rms_max': 0.04
    },
    'angry': {
        'rms_min': 0.1,
        'f0_std_min': 50
    },
    'neutral_reading': {
        'f0_std_max': 10,
        'onset_rate_max': 4
    }
}

# =============================================================================
# NATURALNESS SCORE WEIGHTS
# =============================================================================
NATURALNESS = {
    'pitch_variation': {
        'optimal_range': (15, 40),  # Hz
        'weight': 25
    },
    'dynamic_range': {
        'good_threshold': 18,  # dB
        'weight': 25
    },
    'speed': {
        'optimal_range': (3, 5.5),  # onset/s
        'weight': 25
    },
    'harmonic_ratio': {
        'good_threshold': 0.6,
        'weight': 25
    }
}
