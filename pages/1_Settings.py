"""
SETTINGS PAGE
Configure thresholds and scoring parameters
"""

import streamlit as st
import json
import os

st.set_page_config(
    page_title="Settings - Audio Analyzer",
    page_icon="⚙️",
    layout="wide"
)

# Paths
DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data')
CONFIG_PATH = os.path.join(DATA_DIR, 'custom_thresholds.json')

def load_thresholds():
    """Load current thresholds"""
    if os.path.exists(CONFIG_PATH):
        with open(CONFIG_PATH, 'r') as f:
            return json.load(f)
    return get_default_thresholds()

def get_default_thresholds():
    """Default threshold values"""
    return {
        'required_compressions': 2,
        'scoring_mode': 'target',
        
        # Compression detection
        'compression_dr_threshold': 12,
        'compression_dr_heavy': 6,
        'compression_dr_moderate': 12,
        'compression_dr_light': 20,
        'compression_crest_threshold': 10,
        'compression_crest_uncertain': 14,
        
        # Speed detection
        'speed_very_slow': 2.5,
        'speed_slow': 4.0,
        'speed_normal': 6.0,
        
        # Pitch variation
        'pitch_very_monotone': 8,
        'pitch_monotone': 20,
        'pitch_normal': 40,
        
        # Pitch level
        'pitch_low_male': 120,
        'pitch_mid': 165,
        'pitch_high_female': 200,
        
        # Loudness
        'loudness_very_quiet': 0.02,
        'loudness_quiet': 0.03,
        'loudness_normal': 0.08,
        'loudness_loud': 0.12,
        
        # Articulation
        'articulation_clarity_unclear': 0.5,
        'articulation_clarity_average': 0.7,
        'articulation_hnr_noisy': 8,
        'articulation_hnr_average': 15,
        
        # Attack pattern
        'attack_soft_start_ratio': 0.5,
        'attack_strong_end_ratio': 0.9,
        'attack_strong_start_ratio': 0.7,
        'attack_natural_fade_ratio': 0.7,
        'attack_flat_envelope_std': 0.15,
    }

def save_thresholds(thresholds):
    """Save thresholds to file"""
    os.makedirs(DATA_DIR, exist_ok=True)
    with open(CONFIG_PATH, 'w') as f:
        json.dump(thresholds, f, indent=2)

# Page content
st.title("⚙️ Settings")
st.markdown("Configure analysis thresholds and scoring parameters")

# Load current values
current = load_thresholds()
defaults = get_default_thresholds()

# Tabs for different setting categories
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "🎯 Scoring", 
    "🎚️ Compression", 
    "🏃 Speed", 
    "🎤 Pitch", 
    "✨ Other"
])

with tab1:
    st.header("🎯 Scoring Settings")
    
    st.markdown("""
    **Scoring Mode:**
    - **Target-based**: Reach the required compression count for 100%
    - **Percentage**: Score = compressed chunks / total chunks
    """)
    
    col1, col2 = st.columns(2)
    
    with col1:
        scoring_mode = st.selectbox(
            "Scoring Mode",
            options=['target', 'percentage'],
            index=0 if current.get('scoring_mode', 'target') == 'target' else 1,
            format_func=lambda x: 'Target-based' if x == 'target' else 'Percentage'
        )
    
    with col2:
        required_compressions = st.number_input(
            "Required Compressions (for 100%)",
            min_value=1,
            max_value=50,
            value=current.get('required_compressions', 2),
            help="Number of compressed chunks needed for 100% score in target mode"
        )
    
    st.info("""
    **Example with Target-based mode:**
    - Required = 2, Compressed = 3 → Score = 100% ✓
    - Required = 4, Compressed = 3 → Score = 75%
    """)

with tab2:
    st.header("🎚️ Compression Detection")
    
    st.markdown("**Dynamic Range Thresholds (dB)**")
    st.caption("Lower DR = more compressed")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        dr_heavy = st.number_input(
            "Heavily Compressed (<)",
            min_value=1.0,
            max_value=20.0,
            value=float(current.get('compression_dr_heavy', 6)),
            step=0.5,
            help="Below this = heavily compressed"
        )
    
    with col2:
        dr_moderate = st.number_input(
            "Moderately Compressed (<)",
            min_value=1.0,
            max_value=30.0,
            value=float(current.get('compression_dr_moderate', 12)),
            step=0.5,
            help="Below this (but above heavy) = moderately compressed"
        )
    
    with col3:
        dr_light = st.number_input(
            "Lightly Compressed (<)",
            min_value=1.0,
            max_value=40.0,
            value=float(current.get('compression_dr_light', 20)),
            step=0.5,
            help="Below this (but above moderate) = lightly compressed"
        )
    
    st.markdown("---")
    st.markdown("**Detection Threshold**")
    
    compression_dr_threshold = st.slider(
        "DR Threshold for 'Compressed' label",
        min_value=5.0,
        max_value=25.0,
        value=float(current.get('compression_dr_threshold', 12)),
        step=0.5,
        help="Chunks with DR below this are marked as compressed"
    )
    
    st.markdown("---")
    st.markdown("**Crest Factor Thresholds (for short chunks < 300ms)**")
    
    col1, col2 = st.columns(2)
    
    with col1:
        crest_compressed = st.number_input(
            "Compressed (<)",
            min_value=5.0,
            max_value=20.0,
            value=float(current.get('compression_crest_threshold', 10)),
            step=0.5
        )
    
    with col2:
        crest_uncertain = st.number_input(
            "Uncertain (<)",
            min_value=5.0,
            max_value=25.0,
            value=float(current.get('compression_crest_uncertain', 14)),
            step=0.5
        )

with tab3:
    st.header("🏃 Speed Detection")
    
    st.markdown("**Onset Rate Thresholds (events/second)**")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        speed_very_slow = st.number_input(
            "Very Slow (<)",
            min_value=0.5,
            max_value=5.0,
            value=float(current.get('speed_very_slow', 2.5)),
            step=0.1,
            help="Below this = very slow / stretched"
        )
    
    with col2:
        speed_slow = st.number_input(
            "Slow (<)",
            min_value=1.0,
            max_value=8.0,
            value=float(current.get('speed_slow', 4.0)),
            step=0.1,
            help="Below this (but above very slow) = slow"
        )
    
    with col3:
        speed_normal = st.number_input(
            "Normal (<)",
            min_value=2.0,
            max_value=10.0,
            value=float(current.get('speed_normal', 6.0)),
            step=0.1,
            help="Below this (but above slow) = normal, above = fast"
        )
    
    st.info("""
    **Typical Values:**
    - Very Slow (< 2.5/s): Stretched audio, slow reading
    - Slow (2.5-4/s): Deliberate, clear speech
    - Normal (4-6/s): Conversational speech
    - Fast (> 6/s): Rapid speech
    """)

with tab4:
    st.header("🎤 Pitch Settings")
    
    st.markdown("**Pitch Variation (F0 Std) - Hz**")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        pitch_very_monotone = st.number_input(
            "Very Monotone (<)",
            min_value=1.0,
            max_value=20.0,
            value=float(current.get('pitch_very_monotone', 8)),
            step=1.0
        )
    
    with col2:
        pitch_monotone = st.number_input(
            "Monotone (<)",
            min_value=5.0,
            max_value=40.0,
            value=float(current.get('pitch_monotone', 20)),
            step=1.0
        )
    
    with col3:
        pitch_normal = st.number_input(
            "Normal (<)",
            min_value=10.0,
            max_value=60.0,
            value=float(current.get('pitch_normal', 40)),
            step=1.0
        )
    
    st.markdown("---")
    st.markdown("**Pitch Level (F0 Mean) - Hz**")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        pitch_low = st.number_input(
            "Low Male (<)",
            min_value=80.0,
            max_value=150.0,
            value=float(current.get('pitch_low_male', 120)),
            step=5.0
        )
    
    with col2:
        pitch_mid = st.number_input(
            "Mid (<)",
            min_value=120.0,
            max_value=200.0,
            value=float(current.get('pitch_mid', 165)),
            step=5.0
        )
    
    with col3:
        pitch_high = st.number_input(
            "High Female (<)",
            min_value=150.0,
            max_value=250.0,
            value=float(current.get('pitch_high_female', 200)),
            step=5.0
        )

with tab5:
    st.header("✨ Other Settings")
    
    st.markdown("**Loudness (RMS)**")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        loudness_vq = st.number_input(
            "Very Quiet (<)",
            min_value=0.005,
            max_value=0.05,
            value=float(current.get('loudness_very_quiet', 0.02)),
            step=0.005,
            format="%.3f"
        )
    
    with col2:
        loudness_q = st.number_input(
            "Quiet (<)",
            min_value=0.01,
            max_value=0.08,
            value=float(current.get('loudness_quiet', 0.03)),
            step=0.005,
            format="%.3f"
        )
    
    with col3:
        loudness_n = st.number_input(
            "Normal (<)",
            min_value=0.03,
            max_value=0.15,
            value=float(current.get('loudness_normal', 0.08)),
            step=0.01,
            format="%.3f"
        )
    
    with col4:
        loudness_l = st.number_input(
            "Loud (<)",
            min_value=0.05,
            max_value=0.2,
            value=float(current.get('loudness_loud', 0.12)),
            step=0.01,
            format="%.3f"
        )
    
    st.markdown("---")
    st.markdown("**Articulation**")
    
    col1, col2 = st.columns(2)
    
    with col1:
        art_clarity_unclear = st.slider(
            "Spectral Clarity - Unclear (<)",
            min_value=0.2,
            max_value=0.7,
            value=float(current.get('articulation_clarity_unclear', 0.5)),
            step=0.05,
            format="%.0f%%"
        )
        
        art_hnr_noisy = st.number_input(
            "HNR - Noisy (< dB)",
            min_value=2.0,
            max_value=15.0,
            value=float(current.get('articulation_hnr_noisy', 8)),
            step=1.0
        )
    
    with col2:
        art_clarity_avg = st.slider(
            "Spectral Clarity - Average (<)",
            min_value=0.4,
            max_value=0.9,
            value=float(current.get('articulation_clarity_average', 0.7)),
            step=0.05,
            format="%.0f%%"
        )
        
        art_hnr_avg = st.number_input(
            "HNR - Average (< dB)",
            min_value=5.0,
            max_value=25.0,
            value=float(current.get('articulation_hnr_average', 15)),
            step=1.0
        )
    
    st.markdown("---")
    st.markdown("**Attack Pattern Detection**")
    
    col1, col2 = st.columns(2)
    
    with col1:
        attack_soft = st.slider(
            "Soft Start Ratio",
            min_value=0.2,
            max_value=0.7,
            value=float(current.get('attack_soft_start_ratio', 0.5)),
            step=0.05,
            help="RMS start < this × RMS mid = soft start"
        )
        
        attack_strong_start = st.slider(
            "Strong Start Ratio",
            min_value=0.5,
            max_value=0.9,
            value=float(current.get('attack_strong_start_ratio', 0.7)),
            step=0.05
        )
    
    with col2:
        attack_strong_end = st.slider(
            "Strong End Ratio",
            min_value=0.7,
            max_value=1.0,
            value=float(current.get('attack_strong_end_ratio', 0.9)),
            step=0.05
        )
        
        attack_fade = st.slider(
            "Natural Fade Ratio",
            min_value=0.4,
            max_value=0.8,
            value=float(current.get('attack_natural_fade_ratio', 0.7)),
            step=0.05
        )

# Save buttons
st.markdown("---")

col1, col2, col3 = st.columns([1, 1, 2])

with col1:
    if st.button("💾 Save Settings", type="primary", use_container_width=True):
        new_thresholds = {
            'required_compressions': required_compressions,
            'scoring_mode': scoring_mode,
            
            'compression_dr_threshold': compression_dr_threshold,
            'compression_dr_heavy': dr_heavy,
            'compression_dr_moderate': dr_moderate,
            'compression_dr_light': dr_light,
            'compression_crest_threshold': crest_compressed,
            'compression_crest_uncertain': crest_uncertain,
            
            'speed_very_slow': speed_very_slow,
            'speed_slow': speed_slow,
            'speed_normal': speed_normal,
            
            'pitch_very_monotone': pitch_very_monotone,
            'pitch_monotone': pitch_monotone,
            'pitch_normal': pitch_normal,
            'pitch_low_male': pitch_low,
            'pitch_mid': pitch_mid,
            'pitch_high_female': pitch_high,
            
            'loudness_very_quiet': loudness_vq,
            'loudness_quiet': loudness_q,
            'loudness_normal': loudness_n,
            'loudness_loud': loudness_l,
            
            'articulation_clarity_unclear': art_clarity_unclear,
            'articulation_clarity_average': art_clarity_avg,
            'articulation_hnr_noisy': art_hnr_noisy,
            'articulation_hnr_average': art_hnr_avg,
            
            'attack_soft_start_ratio': attack_soft,
            'attack_strong_end_ratio': attack_strong_end,
            'attack_strong_start_ratio': attack_strong_start,
            'attack_natural_fade_ratio': attack_fade,
        }
        
        save_thresholds(new_thresholds)
        st.success("✅ Settings saved!")

with col2:
    if st.button("🔄 Reset to Default", use_container_width=True):
        save_thresholds(get_default_thresholds())
        st.success("✅ Reset to defaults!")
        st.rerun()

with col3:
    st.caption("Settings are saved locally and persist across sessions.")
