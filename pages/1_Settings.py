"""
SETTINGS - Full Configuration
Design: Swiss Minimalism
"""

import streamlit as st
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from styles import SWISS_CSS

st.set_page_config(page_title="Settings - CHUNKS", page_icon="⚙️", layout="wide")
st.markdown(SWISS_CSS, unsafe_allow_html=True)

# Config
DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data')
CONFIG_PATH = os.path.join(DATA_DIR, 'config.json')

DEFAULT_CONFIG = {
    'required_compressions': 2,
    'scoring_mode': 'target',
    'light_compression_weight': 50,
    'compression_dr_threshold': 12,
    'compression_dr_light': 18,
    'compression_crest_threshold': 10,
    'compression_crest_light': 14,
    'min_chunk_duration': 0.1,
    'silence_threshold_db': 25,
    'min_pause_duration': 0.08,
    'sign_weak_start_ratio': 0.5,
    'sign_strong_end_ratio': 0.9,
    'sign_flat_envelope_std': 0.15,
    'sign_low_dr': 12,
}

def load_config():
    if os.path.exists(CONFIG_PATH):
        with open(CONFIG_PATH, 'r') as f:
            return {**DEFAULT_CONFIG, **json.load(f)}
    return DEFAULT_CONFIG.copy()

def save_config(config):
    os.makedirs(DATA_DIR, exist_ok=True)
    with open(CONFIG_PATH, 'w') as f:
        json.dump(config, f, indent=2)

# Page
st.markdown("""
<h1 style="font-size: 2rem; font-weight: 700; margin-bottom: 8px;">Settings</h1>
<p style="color: #666; margin-bottom: 32px;">Configure analysis parameters</p>
""", unsafe_allow_html=True)

config = load_config()

tab1, tab2, tab3, tab4 = st.tabs(["Scoring", "Detection", "Chunks", "Signs"])

with tab1:
    st.markdown("### Scoring")
    st.markdown("""
    - **Hard** = 100%
    - **Light** = X% (configurable)
    - **Score** = (Hard + Light × Weight) / Required
    """)
    
    col1, col2 = st.columns(2)
    with col1:
        config['required_compressions'] = st.number_input(
            "Required Compressions", 1, 50, config['required_compressions'])
        config['scoring_mode'] = st.selectbox(
            "Mode", ['target', 'percentage'],
            index=0 if config['scoring_mode'] == 'target' else 1,
            format_func=lambda x: 'Target-based' if x == 'target' else 'Percentage')
    with col2:
        config['light_compression_weight'] = st.slider(
            "Light Weight", 0, 100, config['light_compression_weight'], format="%d%%")
    
    st.markdown("---")
    st.markdown("**Example**")
    ex_h = st.number_input("Hard:", 0, 20, 1)
    ex_l = st.number_input("Light:", 0, 20, 2)
    w = config['light_compression_weight'] / 100
    eff = ex_h + ex_l * w
    req = config['required_compressions']
    sc = min(eff / req, 1) * 100 if config['scoring_mode'] == 'target' and req > 0 else (eff / (ex_h + ex_l) * 100 if ex_h + ex_l > 0 else 0)
    st.info(f"**{ex_h}** × 100% + **{ex_l}** × {config['light_compression_weight']}% = **{eff:.1f}** / {req} = **{sc:.0f}%**")

with tab2:
    st.markdown("### Compression Detection")
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("**Dynamic Range**")
        config['compression_dr_threshold'] = st.slider("Hard (<)", 5, 20, int(config['compression_dr_threshold']), format="%d dB")
        config['compression_dr_light'] = st.slider("Light (<)", 10, 30, int(config['compression_dr_light']), format="%d dB")
    with col2:
        st.markdown("**Crest Factor** (short chunks)")
        config['compression_crest_threshold'] = st.slider("Hard (<)", 5, 15, int(config['compression_crest_threshold']), format="%d dB")
        config['compression_crest_light'] = st.slider("Light (<)", 8, 20, int(config['compression_crest_light']), format="%d dB")

with tab3:
    st.markdown("### Chunk Detection")
    col1, col2 = st.columns(2)
    with col1:
        config['min_chunk_duration'] = st.slider("Min Chunk Duration", 0.05, 0.5, float(config['min_chunk_duration']), format="%.2fs")
        config['silence_threshold_db'] = st.slider("Silence Threshold", 15, 40, int(config['silence_threshold_db']), format="%d dB")
    with col2:
        config['min_pause_duration'] = st.slider("Min Pause Duration", 0.03, 0.3, float(config['min_pause_duration']), format="%.2fs")

with tab4:
    st.markdown("### Compression Signs")
    col1, col2 = st.columns(2)
    with col1:
        config['sign_weak_start_ratio'] = st.slider("Weak Start Ratio", 0.2, 0.7, float(config['sign_weak_start_ratio']))
        config['sign_strong_end_ratio'] = st.slider("Strong End Ratio", 0.7, 1.0, float(config['sign_strong_end_ratio']))
    with col2:
        config['sign_flat_envelope_std'] = st.slider("Flat Envelope Std", 0.05, 0.3, float(config['sign_flat_envelope_std']))
        config['sign_low_dr'] = st.slider("Low DR", 5, 20, int(config['sign_low_dr']), format="%d dB")

st.markdown("---")
col1, col2, _ = st.columns([1, 1, 3])
with col1:
    if st.button("Save", type="primary", use_container_width=True):
        save_config(config)
        st.success("Saved!")
with col2:
    if st.button("Reset", use_container_width=True):
        save_config(DEFAULT_CONFIG)
        st.rerun()
