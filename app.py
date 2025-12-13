"""
CHUNKS - Audio Compression Analyzer
Design: Swiss Minimalism
"""

import streamlit as st
import numpy as np
import pandas as pd
import json
import os
import sys
import base64
import textwrap
import warnings
warnings.filterwarnings('ignore')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from core.audio_loader import load_from_bytes, get_audio_info, split_into_chunks_v2, get_pauses
from core.feature_extractor import extract_all_features, extract_chunk_features
from core.labeler import generate_all_labels, generate_summary_tags
from core.database import AudioDatabase
from visualization.charts import create_combined_chart, create_envelope_chart
from styles import (
    SWISS_CSS, 
    get_header_html, 
    get_score_card_html, 
    get_stats_grid_html,
    get_signs_block_html,
    get_chunks_grid_html,
    get_section_title_html
)

# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title="CHUNKS",
    page_icon="🎵",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Apply CSS
st.markdown(SWISS_CSS, unsafe_allow_html=True)

# ============================================================
# CONFIG
# ============================================================

DEFAULT_CONFIG = {
    'required_compressions': 1,
    'scoring_mode': 'target',
    'light_compression_weight': 80,
    'compression_dr_threshold': 17,
    'compression_dr_light': 24,
    'compression_crest_threshold': 15,
    'compression_crest_light': 19,
    'min_chunk_duration': 0.1,
    'silence_threshold_db': 25,
    'min_pause_duration': 0.08,
    'sign_weak_start_ratio': 0.5,
    'sign_strong_end_ratio': 0.9,
    'sign_flat_envelope_std': 0.15,
    'sign_low_dr': 12,
}

def load_config():
    config_path = os.path.join(os.path.dirname(__file__), 'data', 'config.json')
    if os.path.exists(config_path):
        with open(config_path, 'r') as f:
            saved = json.load(f)
            return {**DEFAULT_CONFIG, **saved}
    return DEFAULT_CONFIG.copy()

def save_config(config):
    config_path = os.path.join(os.path.dirname(__file__), 'data', 'config.json')
    os.makedirs(os.path.dirname(config_path), exist_ok=True)
    with open(config_path, 'w') as f:
        json.dump(config, f, indent=2)

def get_logo_base64():
    logo_path = os.path.join(os.path.dirname(__file__), 'assets', 'logo.png')
    if os.path.exists(logo_path):
        with open(logo_path, 'rb') as f:
            return base64.b64encode(f.read()).decode()
    return None

# ============================================================
# DATABASE
# ============================================================

@st.cache_resource
def get_database():
    return AudioDatabase('data/audio_analysis.db')

db = get_database()

if 'results' not in st.session_state:
    st.session_state.results = {}

# ============================================================
# ANALYSIS FUNCTIONS
# ============================================================

def count_compression_signs(chunk_features: dict, config: dict) -> dict:
    """Count compression signs in a chunk"""
    signs = {
        'weak_start': False,
        'strong_end': False,
        'flat_envelope': False,
        'increasing_pattern': False,
        'low_dr': False
    }
    
    rms_start = chunk_features.get('rms_start', 0)
    rms_mid = chunk_features.get('rms_mid', 1)
    rms_end = chunk_features.get('rms_end', 0)
    envelope = chunk_features.get('envelope', [])
    dr = chunk_features.get('dynamic_range', 100)
    
    if rms_mid > 0:
        if rms_start < config['sign_weak_start_ratio'] * rms_mid:
            signs['weak_start'] = True
        if rms_end > config['sign_strong_end_ratio'] * rms_mid:
            signs['strong_end'] = True
    
    if len(envelope) > 0:
        if np.std(envelope) < config['sign_flat_envelope_std']:
            signs['flat_envelope'] = True
        if len(envelope) >= 3 and envelope[0] < envelope[1] < envelope[2]:
            signs['increasing_pattern'] = True
    
    if dr < config['sign_low_dr']:
        signs['low_dr'] = True
    
    return signs


def classify_compression(chunk_features: dict, config: dict) -> str:
    """Classify chunk compression level"""
    dr = chunk_features.get('dynamic_range', 100)
    crest = chunk_features.get('crest_factor', 100)
    duration = chunk_features.get('duration', 1.0)
    
    if duration < 0.3:
        if crest < config['compression_crest_threshold']:
            return 'hard'
        elif crest < config['compression_crest_light']:
            return 'light'
        return 'natural'
    else:
        if dr < config['compression_dr_threshold']:
            return 'hard'
        elif dr < config['compression_dr_light']:
            return 'light'
        return 'natural'


def calculate_score(hard_count: int, light_count: int, config: dict) -> float:
    """Calculate compression score"""
    required = config['required_compressions']
    light_weight = config['light_compression_weight'] / 100.0
    effective = hard_count + (light_count * light_weight)
    
    if config['scoring_mode'] == 'target':
        return min(effective / required, 1.0) * 100 if required > 0 else 0
    else:
        total = hard_count + light_count
        return (effective / total * 100) if total > 0 else 0


def analyze_audio(audio_bytes: bytes, filename: str, config: dict) -> dict:
    """Analyze audio file"""
    ext = filename.split('.')[-1].lower() if '.' in filename else 'wav'
    
    y, sr = load_from_bytes(audio_bytes, ext)
    audio_info = get_audio_info(y, sr)
    
    features = extract_all_features(y, sr)
    features.update(audio_info)
    
    chunks = split_into_chunks_v2(y, sr, 
        top_db=config['silence_threshold_db'],
        min_duration=config['min_chunk_duration'])
    pauses = get_pauses(y, sr, min_pause_ms=int(config['min_pause_duration'] * 1000))
    
    features['num_chunks'] = len(chunks)
    features['num_pauses'] = len(pauses)
    features['pause_ratio'] = sum(p['duration'] for p in pauses) / audio_info['duration'] if audio_info['duration'] > 0 else 0
    
    chunks_data = []
    hard_count = light_count = natural_count = 0
    all_signs = []
    
    for i, chunk in enumerate(chunks):
        chunk_features = extract_chunk_features(chunk['audio'], sr)
        chunk_features['duration'] = chunk['duration']
        chunk_labels = generate_all_labels(chunk_features)
        
        level = classify_compression(chunk_features, config)
        if level == 'hard':
            hard_count += 1
        elif level == 'light':
            light_count += 1
        else:
            natural_count += 1
        
        signs = count_compression_signs(chunk_features, config)
        all_signs.append(signs)
        
        chunks_data.append({
            'index': i + 1,
            'start_time': chunk['start_time'],
            'end_time': chunk['end_time'],
            'duration': chunk['duration'],
            'dynamic_range': chunk_features.get('dynamic_range', 0),
            'crest_factor': chunk_features.get('crest_factor', 0),
            'rms_mean': chunk_features.get('rms_mean', 0),
            'f0_mean': chunk_features.get('f0_mean', 0),
            'f0_std': chunk_features.get('f0_std', 0),
            'onset_rate': chunk_features.get('onset_rate', 0),
            'compression_level': level,
            'compression_signs': signs,
            'sign_count': sum(signs.values()),
            'speed_label': chunk_labels['speed']['label'],
            'attack_type': chunk_features.get('attack_type', 'unknown'),
            'rms_start': chunk_features.get('rms_start', 0),
            'rms_mid': chunk_features.get('rms_mid', 0),
            'rms_end': chunk_features.get('rms_end', 0),
            'envelope': chunk_features.get('envelope', [])
        })
    
    features['hard_compressed'] = hard_count
    features['light_compressed'] = light_count
    features['natural_chunks'] = natural_count
    features['compressed_chunks'] = hard_count + light_count
    
    score = calculate_score(hard_count, light_count, config)
    features['compression_score'] = score
    features['required_compressions'] = config['required_compressions']
    features['light_weight'] = config['light_compression_weight']
    
    total_signs = {k: sum(1 for s in all_signs if s[k]) for k in all_signs[0]} if all_signs else {}
    features['compression_signs_detail'] = total_signs
    features['compression_signs'] = sum(total_signs.values())
    
    labels = generate_all_labels(features)
    tags = generate_summary_tags(features, labels)
    analysis_id = db.save_analysis(filename, features, labels, tags, chunks_data)
    
    return {
        'id': analysis_id,
        'filename': filename,
        'y': y,
        'sr': sr,
        'features': features,
        'labels': labels,
        'tags': tags,
        'chunks': chunks_data,
        'pauses': pauses,
        'score': score
    }

# ============================================================
# RENDER FUNCTIONS
# ============================================================

def render_chunk_details(chunks: list):
    """Render chunk details table and envelope"""
    if not chunks:
        st.info("No chunks to display")
        return
    
    df = pd.DataFrame([{
        '#': c['index'],
        'Duration': f"{c['duration']:.2f}s",
        'Status': '● Hard' if c['compression_level'] == 'hard' else ('◐ Light' if c['compression_level'] == 'light' else '○ Natural'),
        'DR': f"{c['dynamic_range']:.1f}",
        'Crest': f"{c['crest_factor']:.1f}",
        'Signs': c['sign_count'],
        'Speed': c['speed_label'],
    } for c in chunks])
    
    st.dataframe(df, use_container_width=True, hide_index=True)
    
    st.markdown(get_section_title_html("Envelope Analysis"), unsafe_allow_html=True)
    
    selected = st.selectbox(
        "Select chunk:",
        options=range(len(chunks)),
        format_func=lambda x: f"#{x+1} - {chunks[x]['compression_level'].upper()}"
    )
    
    chunk = chunks[selected]
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("RMS Start", f"{chunk['rms_start']:.4f}")
    with col2:
        st.metric("RMS Mid", f"{chunk['rms_mid']:.4f}")
    with col3:
        st.metric("RMS End", f"{chunk['rms_end']:.4f}")
    with col4:
        st.metric("Signs", chunk['sign_count'])
    
    if chunk.get('envelope'):
        fig = create_envelope_chart(chunk['envelope'], f"Chunk #{chunk['index']}")
        st.plotly_chart(fig, use_container_width=True)


def render_charts(y: np.ndarray, sr: int, features: dict, file_key: str = ""):
    """Render audio charts"""
    col1, col2 = st.columns([4, 1])
    
    with col2:
        st.markdown("**Charts**")
        show_waveform = st.checkbox("Waveform", value=True, key=f"waveform_{file_key}")
        show_spectrogram = st.checkbox("Spectrogram", value=True, key=f"spectrogram_{file_key}")
        show_pitch = st.checkbox("Pitch", value=True, key=f"pitch_{file_key}")
        show_intensity = st.checkbox("Intensity", value=False, key=f"intensity_{file_key}")
    
    with col1:
        fig = create_combined_chart(y, sr, features,
            show_waveform=show_waveform,
            show_spectrogram=show_spectrogram,
            show_pitch=show_pitch,
            show_intensity=show_intensity,
            show_centroid=False)
        st.plotly_chart(fig, use_container_width=True)


def render_metrics(features: dict, labels: dict):
    """Render all metrics"""
    st.markdown(get_section_title_html("Compression"), unsafe_allow_html=True)
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Dynamic Range", f"{features.get('dynamic_range', 0):.1f} dB")
    c2.metric("Crest Factor", f"{features.get('crest_factor', 0):.1f} dB")
    c3.metric("Total Signs", features.get('compression_signs', 0))
    c4.metric("Label", labels['compression']['label'])
    
    st.markdown(get_section_title_html("Speed"), unsafe_allow_html=True)
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Onset Rate", f"{features.get('onset_rate', 0):.1f} /s")
    c2.metric("Tempo", f"{features.get('tempo', 0):.0f} BPM")
    c3.metric("Avg Interval", f"{features.get('avg_onset_interval', 0)*1000:.0f} ms")
    c4.metric("Label", labels['speed']['label'])
    
    st.markdown(get_section_title_html("Pitch"), unsafe_allow_html=True)
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("F0 Mean", f"{features.get('f0_mean', 0):.0f} Hz")
    c2.metric("F0 Std", f"{features.get('f0_std', 0):.1f} Hz")
    c3.metric("F0 Range", f"{features.get('f0_range', 0):.0f} Hz")
    c4.metric("Variation", labels['pitch_variation']['label'])


# ============================================================
# SIDEBAR
# ============================================================

def render_sidebar():
    """Render sidebar"""
    with st.sidebar:
        # Logo at top
        logo_path = os.path.join(os.path.dirname(__file__), 'assets', 'logo.png')
        if os.path.exists(logo_path):
            st.image(logo_path, width=120)
        
        
        # Settings section
        st.markdown("### Scoring")
        
        config = load_config()
        
        config['required_compressions'] = st.number_input(
            "Required",
            min_value=1, max_value=50,
            value=config['required_compressions']
        )
        
        config['scoring_mode'] = st.radio(
            "Mode",
            options=['target', 'percentage'],
            index=0 if config['scoring_mode'] == 'target' else 1,
            format_func=lambda x: 'Target' if x == 'target' else '%',
            horizontal=True
        )
        
        config['light_compression_weight'] = st.slider(
            "Light Weight",
            min_value=0, max_value=100,
            value=config['light_compression_weight'],
            format="%d%%"
        )
        
        
        st.markdown("### Detection")
        
        config['compression_dr_threshold'] = st.slider(
            "Hard DR <",
            min_value=5, max_value=20,
            value=int(config['compression_dr_threshold']),
            format="%d dB"
        )
        
        config['compression_dr_light'] = st.slider(
            "Light DR <",
            min_value=10, max_value=30,
            value=int(config['compression_dr_light']),
            format="%d dB"
        )
        
        
        st.markdown("### Chunks")
        
        config['min_chunk_duration'] = st.slider(
            "Min Duration",
            min_value=0.05, max_value=0.5,
            value=float(config['min_chunk_duration']),
            format="%.2fs"
        )
        
        config['silence_threshold_db'] = st.slider(
            "Silence",
            min_value=15, max_value=40,
            value=int(config['silence_threshold_db']),
            format="%d dB"
        )
        
        return config


# ============================================================
# MAIN
# ============================================================

def main():
    # Header - Display logo at the very top
    st.markdown(get_header_html(get_logo_base64()), unsafe_allow_html=True)
    
    # Sidebar
    config = render_sidebar()
    
    # Input
    st.markdown(get_section_title_html("Input Audio"), unsafe_allow_html=True)
    
    tab1, tab2 = st.tabs(["Upload", "Record"])
    
    with tab1:
        uploaded = st.file_uploader(
            "files",
            type=['wav', 'mp3', 'ogg', 'flac'],
            accept_multiple_files=True,
            label_visibility="collapsed"
        )
    
    with tab2:
        recorded = st.audio_input("mic", label_visibility="collapsed")
    
    # Process
    if uploaded or recorded:
        with st.spinner("Analyzing..."):
            results = {}
            
            if uploaded:
                for f in uploaded:
                    results[f.name] = analyze_audio(f.read(), f.name, config)
            
            if recorded:
                results["recording.wav"] = analyze_audio(recorded.read(), "recording.wav", config)
            
            st.session_state.results = results
    
    # Display
    if st.session_state.results:
        results = st.session_state.results
        
        for filename, result in results.items():
            if len(results) > 1:
                st.markdown(f"### {filename}")
            
            st.audio(result['y'], sample_rate=result['sr'])
            
            # Score card
            f = result['features']
            st.markdown(get_score_card_html(
                result['score'],
                f['hard_compressed'],
                f['light_compressed'],
                f['required_compressions'],
                f['num_chunks'],
                f['light_weight']
            ), unsafe_allow_html=True)
            
            # Stats
            st.markdown(get_stats_grid_html(
                f['num_chunks'],
                f['hard_compressed'],
                f['light_compressed'],
                f['natural_chunks'],
                f['num_pauses'],
                f['duration']
            ), unsafe_allow_html=True)
            
            # Signs
            st.markdown(get_signs_block_html(
                f.get('compression_signs_detail', {})
            ), unsafe_allow_html=True)
            
            # Chunks
            st.markdown(get_section_title_html("Chunks"), unsafe_allow_html=True)
            st.markdown(get_chunks_grid_html(result['chunks']), unsafe_allow_html=True)
            
            # Tabs
            st.markdown(get_section_title_html("Details"), unsafe_allow_html=True)
            t1, t2, t3 = st.tabs(["Chunks", "Charts", "Metrics"])
            
            with t1:
                render_chunk_details(result['chunks'])
            with t2:
                render_charts(result['y'], result['sr'], f, file_key=filename)
            with t3:
                render_metrics(f, result['labels'])
            
            if len(results) > 1:
                st.markdown("---")
    
    else:
        st.markdown(textwrap.dedent("""\
        <div style="text-align: center; padding: 80px 20px; color: #000000;">
            <p style="font-size: 3rem; margin-bottom: 16px;">🎵</p>
            <p style="font-size: 1.25rem; color: #000000; font-weight: 700; text-transform: uppercase;">Upload audio or record to analyze</p>
            <p style="font-size: 0.85rem; color: #444444;">WAV, MP3, OGG, FLAC</p>
        </div>
        """).strip(), unsafe_allow_html=True)


if __name__ == "__main__":
    main()