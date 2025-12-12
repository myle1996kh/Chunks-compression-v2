"""
LABELER
Assign labels based on extracted features
"""

import numpy as np
from typing import Dict, List, Tuple
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config.thresholds import (
    COMPRESSION, SPEED, PITCH, LOUDNESS, 
    ARTICULATION, PAUSE, ATTACK, EMOTION, NATURALNESS
)
from config.labels import (
    COMPRESSION_LABELS, SPEED_LABELS, PITCH_LABELS, LOUDNESS_LABELS,
    ARTICULATION_LABELS, PAUSE_LABELS, ATTACK_LABELS, EMOTION_LABELS,
    NATURALNESS_LABELS
)


def get_compression_label(dynamic_range: float, crest_factor: float = None, 
                          chunk_duration: float = None) -> Tuple[str, Dict]:
    """Get compression label based on dynamic range and crest factor"""
    
    # For short chunks, use crest factor
    if chunk_duration is not None and chunk_duration < 0.3 and crest_factor is not None:
        if crest_factor < COMPRESSION['crest_factor']['compressed']:
            key = 'heavily_compressed'
        elif crest_factor < COMPRESSION['crest_factor']['uncertain']:
            key = 'moderately_compressed'
        else:
            key = 'natural'
    else:
        # Use dynamic range
        if dynamic_range < COMPRESSION['dynamic_range']['heavily_compressed']:
            key = 'heavily_compressed'
        elif dynamic_range < COMPRESSION['dynamic_range']['moderately_compressed']:
            key = 'moderately_compressed'
        elif dynamic_range < COMPRESSION['dynamic_range']['lightly_compressed']:
            key = 'lightly_compressed'
        else:
            key = 'natural'
    
    return key, COMPRESSION_LABELS[key]


def get_speed_label(onset_rate: float) -> Tuple[str, Dict]:
    """Get speed label based on onset rate"""
    
    if onset_rate < SPEED['onset_rate']['very_slow']:
        key = 'very_slow'
    elif onset_rate < SPEED['onset_rate']['slow']:
        key = 'slow'
    elif onset_rate < SPEED['onset_rate']['normal']:
        key = 'normal'
    else:
        key = 'fast'
    
    return key, SPEED_LABELS[key]


def get_pitch_variation_label(f0_std: float) -> Tuple[str, Dict]:
    """Get pitch variation label"""
    
    if f0_std < PITCH['f0_std']['very_monotone']:
        key = 'very_monotone'
    elif f0_std < PITCH['f0_std']['monotone']:
        key = 'monotone'
    elif f0_std < PITCH['f0_std']['normal']:
        key = 'normal'
    else:
        key = 'very_expressive'
    
    return key, PITCH_LABELS[key]


def get_pitch_level_label(f0_mean: float) -> str:
    """Get pitch level description"""
    
    if f0_mean < PITCH['f0_level']['low_male']:
        return 'Low (Male)'
    elif f0_mean < PITCH['f0_level']['mid']:
        return 'Mid (Male/Female)'
    elif f0_mean < PITCH['f0_level']['high_female']:
        return 'High (Female)'
    else:
        return 'Very High'


def get_loudness_label(rms_mean: float) -> Tuple[str, Dict]:
    """Get loudness label"""
    
    if rms_mean < LOUDNESS['rms']['very_quiet']:
        key = 'very_quiet'
    elif rms_mean < LOUDNESS['rms']['quiet']:
        key = 'quiet'
    elif rms_mean < LOUDNESS['rms']['normal']:
        key = 'normal'
    elif rms_mean < LOUDNESS['rms']['loud']:
        key = 'loud'
    else:
        key = 'very_loud'
    
    return key, LOUDNESS_LABELS[key]


def get_articulation_label(articulation_score: float) -> Tuple[str, Dict]:
    """Get articulation clarity label"""
    
    if articulation_score >= 80:
        key = 'very_clear'
    elif articulation_score >= 60:
        key = 'clear'
    elif articulation_score >= 40:
        key = 'average'
    else:
        key = 'unclear'
    
    return key, ARTICULATION_LABELS[key]


def get_pause_label(pause_ratio: float) -> Tuple[str, Dict]:
    """Get pause pattern label"""
    
    if pause_ratio < PAUSE['ratio']['continuous']:
        key = 'continuous'
    elif pause_ratio < PAUSE['ratio']['normal']:
        key = 'normal'
    else:
        key = 'many_pauses'
    
    return key, PAUSE_LABELS[key]


def get_attack_label(attack_type: str) -> Tuple[str, Dict]:
    """Get attack pattern label"""
    
    if attack_type in ATTACK_LABELS:
        return attack_type, ATTACK_LABELS[attack_type]
    return 'variable', ATTACK_LABELS['variable']


def calculate_naturalness_score(features: Dict) -> int:
    """Calculate naturalness score (0-100)"""
    
    score = 0
    
    # Pitch variation (0-25)
    f0_std = features.get('f0_std', 0)
    opt_min, opt_max = NATURALNESS['pitch_variation']['optimal_range']
    if opt_min <= f0_std <= opt_max:
        score += 25
    elif f0_std < opt_min / 2 or f0_std > opt_max * 1.5:
        score += 5
    else:
        score += 15
    
    # Dynamic range (0-25)
    dr = features.get('dynamic_range', 0)
    if dr > NATURALNESS['dynamic_range']['good_threshold']:
        score += 25
    elif dr > NATURALNESS['dynamic_range']['good_threshold'] * 0.7:
        score += 15
    else:
        score += 5
    
    # Speed (0-25)
    onset_rate = features.get('onset_rate', 0)
    opt_min, opt_max = NATURALNESS['speed']['optimal_range']
    if opt_min <= onset_rate <= opt_max:
        score += 25
    elif onset_rate < opt_min * 0.7 or onset_rate > opt_max * 1.3:
        score += 5
    else:
        score += 15
    
    # Harmonic ratio (0-25)
    harmonic = features.get('harmonic_ratio', 0)
    if harmonic > NATURALNESS['harmonic_ratio']['good_threshold']:
        score += 25
    elif harmonic > NATURALNESS['harmonic_ratio']['good_threshold'] * 0.7:
        score += 15
    else:
        score += 5
    
    return score


def get_naturalness_label(score: int) -> Tuple[str, Dict]:
    """Get naturalness label from score"""
    
    for key, info in NATURALNESS_LABELS.items():
        min_score, max_score = info['score_range']
        if min_score <= score < max_score:
            return key, info
    
    return 'natural', NATURALNESS_LABELS['natural']


def get_emotion_label(features: Dict) -> Tuple[str, Dict]:
    """Estimate emotion from features"""
    
    f0_mean = features.get('f0_mean', 0)
    f0_std = features.get('f0_std', 0)
    onset_rate = features.get('onset_rate', 0)
    rms_mean = features.get('rms_mean', 0)
    
    emotions = []
    
    # Happy/Excited
    happy_crit = EMOTION['happy_excited']
    if (f0_mean > happy_crit['f0_min'] and 
        onset_rate > happy_crit['onset_rate_min'] and 
        rms_mean > happy_crit['rms_min']):
        emotions.append('happy_excited')
    
    # Sad/Tired
    sad_crit = EMOTION['sad_tired']
    if (f0_mean < sad_crit['f0_max'] and 
        onset_rate < sad_crit['onset_rate_max'] and 
        rms_mean < sad_crit['rms_max']):
        emotions.append('sad_tired')
    
    # Angry
    angry_crit = EMOTION['angry']
    if (rms_mean > angry_crit['rms_min'] and 
        f0_std > angry_crit['f0_std_min']):
        emotions.append('angry')
    
    # Neutral/Reading
    neutral_crit = EMOTION['neutral_reading']
    if (f0_std < neutral_crit['f0_std_max'] and 
        onset_rate < neutral_crit['onset_rate_max']):
        emotions.append('reading')
    
    if not emotions:
        return 'neutral', EMOTION_LABELS['neutral']
    
    # Return first detected emotion
    key = emotions[0]
    return key, EMOTION_LABELS[key]


def generate_all_labels(features: Dict) -> Dict:
    """Generate all labels for a set of features"""
    
    # Compression
    comp_key, comp_info = get_compression_label(
        features.get('dynamic_range', 0),
        features.get('crest_factor', None),
        features.get('duration', None)
    )
    
    # Speed
    speed_key, speed_info = get_speed_label(features.get('onset_rate', 0))
    
    # Pitch variation
    pitch_var_key, pitch_var_info = get_pitch_variation_label(features.get('f0_std', 0))
    
    # Pitch level
    pitch_level = get_pitch_level_label(features.get('f0_mean', 0))
    
    # Loudness
    loud_key, loud_info = get_loudness_label(features.get('rms_mean', 0))
    
    # Articulation
    artic_key, artic_info = get_articulation_label(features.get('articulation_score', 0))
    
    # Attack pattern
    attack_key, attack_info = get_attack_label(features.get('attack_type', 'variable'))
    
    # Naturalness
    naturalness_score = calculate_naturalness_score(features)
    nat_key, nat_info = get_naturalness_label(naturalness_score)
    
    # Emotion
    emo_key, emo_info = get_emotion_label(features)
    
    return {
        'compression': {
            'key': comp_key,
            'icon': comp_info['icon'],
            'label': comp_info['label'],
            'description': comp_info['description']
        },
        'speed': {
            'key': speed_key,
            'icon': speed_info['icon'],
            'label': speed_info['label'],
            'description': speed_info['description']
        },
        'pitch_variation': {
            'key': pitch_var_key,
            'icon': pitch_var_info['icon'],
            'label': pitch_var_info['label'],
            'description': pitch_var_info['description']
        },
        'pitch_level': pitch_level,
        'loudness': {
            'key': loud_key,
            'icon': loud_info['icon'],
            'label': loud_info['label'],
            'description': loud_info['description']
        },
        'articulation': {
            'key': artic_key,
            'icon': artic_info['icon'],
            'label': artic_info['label'],
            'description': artic_info['description']
        },
        'attack': {
            'key': attack_key,
            'icon': attack_info['icon'],
            'label': attack_info['label'],
            'description': attack_info['description']
        },
        'naturalness': {
            'score': naturalness_score,
            'key': nat_key,
            'icon': nat_info['icon'],
            'label': nat_info['label'],
            'description': nat_info['description']
        },
        'emotion': {
            'key': emo_key,
            'icon': emo_info['icon'],
            'label': emo_info['label'],
            'description': emo_info['description']
        }
    }


def generate_summary_tags(features: Dict, labels: Dict) -> List[str]:
    """Generate summary tags for quick overview"""
    
    tags = []
    
    # Compression
    if labels['compression']['key'] in ['heavily_compressed', 'moderately_compressed']:
        tags.append('COMPRESSED')
    else:
        tags.append('NATURAL')
    
    # Speed
    if labels['speed']['key'] == 'fast':
        tags.append('FAST')
    elif labels['speed']['key'] in ['slow', 'very_slow']:
        tags.append('SLOW')
    
    # Pitch
    if labels['pitch_variation']['key'] in ['very_monotone', 'monotone']:
        tags.append('MONOTONE')
    elif labels['pitch_variation']['key'] == 'very_expressive':
        tags.append('EXPRESSIVE')
    
    # Loudness
    if labels['loudness']['key'] in ['loud', 'very_loud']:
        tags.append('LOUD')
    elif labels['loudness']['key'] in ['quiet', 'very_quiet']:
        tags.append('QUIET')
    
    # Articulation
    if labels['articulation']['key'] in ['very_clear', 'clear']:
        tags.append('CLEAR')
    elif labels['articulation']['key'] == 'unclear':
        tags.append('UNCLEAR')
    
    # Attack pattern (compression sign)
    if labels['attack']['key'] == 'soft_start':
        tags.append('SOFT→STRONG')
    elif labels['attack']['key'] == 'strong_start':
        tags.append('STRONG→WEAK')
    
    # Special combinations
    onset_rate = features.get('onset_rate', 0)
    f0_std = features.get('f0_std', 0)
    
    if onset_rate < 3 and f0_std < 10:
        tags.append('STRETCHED?')
    
    return tags
