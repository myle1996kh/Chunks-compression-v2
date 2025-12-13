"""
LABEL DEFINITIONS FOR AUDIO CLASSIFICATION
"""

# =============================================================================
# COMPRESSION LABELS
# =============================================================================
COMPRESSION_LABELS = {
    'heavily_compressed': {
        'icon': '🔴',
        'label': 'HEAVILY COMPRESSED',
        'description': 'Audio is flattened, lost details'
    },
    'moderately_compressed': {
        'icon': '🟡',
        'label': 'MODERATELY COMPRESSED',
        'description': 'Some compression applied, fairly even'
    },
    'lightly_compressed': {
        'icon': '🟢',
        'label': 'LIGHTLY COMPRESSED',
        'description': 'Light processing, dynamics preserved'
    },
    'natural': {
        'icon': '⚪',
        'label': 'NATURAL',
        'description': 'No compression, natural variation'
    }
}

# =============================================================================
# SPEED LABELS
# =============================================================================
SPEED_LABELS = {
    'very_slow': {
        'icon': '🐢',
        'label': 'VERY SLOW',
        'description': 'Extended words, possibly stretched'
    },
    'slow': {
        'icon': '🚶',
        'label': 'SLOW',
        'description': 'Deliberate, clear word-by-word'
    },
    'normal': {
        'icon': '🏃',
        'label': 'NORMAL',
        'description': 'Conversational speed'
    },
    'fast': {
        'icon': '🐇',
        'label': 'FAST',
        'description': 'Rapid speech'
    }
}

# =============================================================================
# PITCH VARIATION LABELS
# =============================================================================
PITCH_LABELS = {
    'very_monotone': {
        'icon': '📢',
        'label': 'VERY MONOTONE',
        'description': 'Flat voice like robot/machine reading'
    },
    'monotone': {
        'icon': '😐',
        'label': 'MONOTONE',
        'description': 'Little variation, lacks emotion'
    },
    'normal': {
        'icon': '🎭',
        'label': 'NORMAL',
        'description': 'Natural emphasis patterns'
    },
    'very_expressive': {
        'icon': '🎪',
        'label': 'VERY EXPRESSIVE',
        'description': 'Lively voice, lots of emotion'
    }
}

# =============================================================================
# LOUDNESS LABELS
# =============================================================================
LOUDNESS_LABELS = {
    'very_quiet': {
        'icon': '🔇',
        'label': 'VERY QUIET',
        'description': 'Whisper/far from mic'
    },
    'quiet': {
        'icon': '🔉',
        'label': 'QUIET',
        'description': 'Soft speaking'
    },
    'normal': {
        'icon': '🔈',
        'label': 'NORMAL',
        'description': 'Normal volume'
    },
    'loud': {
        'icon': '🔊',
        'label': 'LOUD',
        'description': 'Speaking loudly'
    },
    'very_loud': {
        'icon': '📣',
        'label': 'VERY LOUD',
        'description': 'Very loud/close to mic'
    }
}

# =============================================================================
# ARTICULATION LABELS
# =============================================================================
ARTICULATION_LABELS = {
    'unclear': {
        'icon': '🌫️',
        'label': 'UNCLEAR',
        'description': 'Mumbling/slurred speech'
    },
    'average': {
        'icon': '☁️',
        'label': 'AVERAGE',
        'description': 'Some clarity issues'
    },
    'clear': {
        'icon': '🌤️',
        'label': 'CLEAR',
        'description': 'Good articulation'
    },
    'very_clear': {
        'icon': '☀️',
        'label': 'VERY CLEAR',
        'description': 'Excellent articulation'
    }
}

# =============================================================================
# PAUSE PATTERN LABELS
# =============================================================================
PAUSE_LABELS = {
    'continuous': {
        'icon': '⏩',
        'label': 'CONTINUOUS',
        'description': 'Speaking without breaks'
    },
    'normal': {
        'icon': '▶️',
        'label': 'NORMAL RHYTHM',
        'description': 'Natural pauses'
    },
    'many_pauses': {
        'icon': '⏸️',
        'label': 'MANY PAUSES',
        'description': 'Thinking/reading pauses'
    }
}

# =============================================================================
# ATTACK PATTERN LABELS
# =============================================================================
ATTACK_LABELS = {
    'soft_start': {
        'icon': '🔴',
        'label': 'SOFT→STRONG',
        'description': 'Weak start, strong end (compression sign)'
    },
    'strong_start': {
        'icon': '🟢',
        'label': 'STRONG→WEAK',
        'description': 'Strong start, natural fade (natural)'
    },
    'flat': {
        'icon': '🟡',
        'label': 'FLAT',
        'description': 'Consistent throughout'
    },
    'variable': {
        'icon': '⚪',
        'label': 'VARIABLE',
        'description': 'Variable pattern'
    }
}

# =============================================================================
# EMOTION LABELS
# =============================================================================
EMOTION_LABELS = {
    'happy_excited': {
        'icon': '😊',
        'label': 'HAPPY/EXCITED',
        'description': 'High pitch + fast + loud'
    },
    'sad_tired': {
        'icon': '😢',
        'label': 'SAD/TIRED',
        'description': 'Low pitch + slow + quiet'
    },
    'angry': {
        'icon': '😠',
        'label': 'ANGRY/STRESSED',
        'description': 'Loud + high variation'
    },
    'neutral': {
        'icon': '🙂',
        'label': 'NEUTRAL',
        'description': 'Normal/balanced'
    },
    'reading': {
        'icon': '😐',
        'label': 'READING/SCRIPT',
        'description': 'Monotone + slow'
    }
}

# =============================================================================
# NATURALNESS LABELS
# =============================================================================
NATURALNESS_LABELS = {
    'very_natural': {
        'icon': '😊',
        'label': 'VERY NATURAL',
        'score_range': (80, 100),
        'description': 'Natural conversational speech'
    },
    'natural': {
        'icon': '🙂',
        'label': 'FAIRLY NATURAL',
        'score_range': (60, 80),
        'description': 'Fairly natural, may be slightly scripted'
    },
    'somewhat_artificial': {
        'icon': '🎭',
        'label': 'SOMEWHAT ARTIFICIAL',
        'score_range': (40, 60),
        'description': 'Signs of processing/reading'
    },
    'artificial': {
        'icon': '🤖',
        'label': 'ARTIFICIAL',
        'score_range': (0, 40),
        'description': 'Machine-like or heavily processed'
    }
}

# =============================================================================
# CATEGORY DEFINITIONS FOR FILTERING
# =============================================================================
METRIC_CATEGORIES = {
    'compression': {
        'name': 'Compression',
        'icon': '🎚️',
        'metrics': ['dynamic_range', 'crest_factor', 'compression_signs']
    },
    'speed': {
        'name': 'Speed',
        'icon': '🏃',
        'metrics': ['onset_rate', 'tempo']
    },
    'pitch': {
        'name': 'Pitch & Expression',
        'icon': '🎤',
        'metrics': ['f0_mean', 'f0_std', 'f0_range']
    },
    'loudness': {
        'name': 'Loudness',
        'icon': '🔊',
        'metrics': ['rms_mean', 'peak_amplitude']
    },
    'articulation': {
        'name': 'Articulation',
        'icon': '✨',
        'metrics': ['spectral_clarity', 'hnr', 'spectral_contrast', 'zcr_std']
    },
    'rhythm': {
        'name': 'Rhythm & Pauses',
        'icon': '⏸️',
        'metrics': ['num_chunks', 'num_pauses', 'pause_ratio', 'avg_pause_duration']
    },
    'spectral': {
        'name': 'Spectral',
        'icon': '🌈',
        'metrics': ['spectral_centroid', 'spectral_bandwidth', 'spectral_rolloff', 'spectral_flatness']
    },
    'emotion': {
        'name': 'Emotion',
        'icon': '😀',
        'metrics': ['emotion_label', 'naturalness_score']
    }
}
