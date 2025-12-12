"""
AUDIO ANALYZER v2 - Main Application
Simplified UI with focus on compression scoring
Theme: CHUNKS (Red)
"""

import streamlit as st
import numpy as np
import pandas as pd
import json
import os
import sys
import base64
import warnings
warnings.filterwarnings('ignore')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from core.audio_loader import load_from_bytes, get_audio_info, split_into_chunks, get_pauses
from core.feature_extractor import extract_all_features, extract_chunk_features
from core.labeler import generate_all_labels, generate_summary_tags
from core.database import AudioDatabase
from visualization.charts import create_combined_chart, create_envelope_chart

# Page config
st.set_page_config(
    page_title="CHUNKS - Audio Analyzer",
    page_icon="🎵",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load logo as base64
def get_logo_base64():
    logo_path = os.path.join(os.path.dirname(__file__), 'assets', 'logo.png')
    if os.path.exists(logo_path):
        with open(logo_path, 'rb') as f:
            return base64.b64encode(f.read()).decode()
    return None

# Load custom thresholds if exists
def load_custom_thresholds():
    config_path = os.path.join(os.path.dirname(__file__), 'data', 'custom_thresholds.json')
    if os.path.exists(config_path):
        with open(config_path, 'r') as f:
            return json.load(f)
    return {
        'required_compressions': 2,
        'scoring_mode': 'target',
        'compression_dr_threshold': 12,
        'compression_crest_threshold': 10
    }

def save_custom_thresholds(thresholds):
    config_path = os.path.join(os.path.dirname(__file__), 'data', 'custom_thresholds.json')
    os.makedirs(os.path.dirname(config_path), exist_ok=True)
    with open(config_path, 'w') as f:
        json.dump(thresholds, f)

# Custom CSS - Red Theme matching CHUNKS logo
st.markdown("""
<style>
    /* ===== GLOBAL THEME - RED ===== */
    :root {
        --primary-red: #C41E3A;
        --primary-red-light: #E63950;
        --primary-red-dark: #8B0000;
        --accent-gold: #FFD700;
        --success-green: #28a745;
        --bg-dark: #1a1a1a;
        --bg-card: #242424;
        --text-light: #ffffff;
        --text-muted: #888888;
    }
    
    /* ===== HEADER WITH LOGO ===== */
    .logo-container {
        text-align: center;
        margin-bottom: 1rem;
    }
    .logo-container img {
        max-width: 200px;
        height: auto;
    }
    .main-header {
        font-size: 2.8rem;
        font-weight: bold;
        background: linear-gradient(90deg, #C41E3A, #E63950);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        text-align: center;
        margin-bottom: 0.5rem;
    }
    .sub-header {
        text-align: center;
        color: #888;
        margin-bottom: 2rem;
        font-size: 1.1rem;
    }
    
    /* ===== SCORE CARD ===== */
    .score-card {
        background: linear-gradient(135deg, #1a1a1a 0%, #2d2d2d 100%);
        border-radius: 24px;
        padding: 40px;
        text-align: center;
        margin: 20px 0;
        border: 2px solid #C41E3A;
        box-shadow: 0 10px 40px rgba(196, 30, 58, 0.2);
    }
    .score-title {
        font-size: 1.3rem;
        color: #aaa;
        margin-bottom: 15px;
        text-transform: uppercase;
        letter-spacing: 2px;
    }
    .score-value {
        font-size: 5rem;
        font-weight: bold;
        line-height: 1;
        margin-bottom: 10px;
    }
    .score-green { color: #28a745; }
    .score-yellow { color: #ffc107; }
    .score-red { color: #C41E3A; }
    .score-subtitle {
        font-size: 1.1rem;
        color: #888;
        margin-top: 15px;
    }
    
    /* ===== PROGRESS BAR ===== */
    .progress-container {
        background: #333;
        border-radius: 15px;
        height: 24px;
        margin: 20px auto;
        overflow: hidden;
        max-width: 400px;
    }
    .progress-bar {
        height: 100%;
        border-radius: 15px;
        transition: width 0.8s ease;
    }
    .progress-green { background: linear-gradient(90deg, #28a745, #34c759); }
    .progress-yellow { background: linear-gradient(90deg, #f39c12, #f1c40f); }
    .progress-red { background: linear-gradient(90deg, #C41E3A, #E63950); }
    
    /* ===== STATS ROW ===== */
    .stats-row {
        display: flex;
        gap: 20px;
        justify-content: center;
        margin: 20px 0;
        flex-wrap: wrap;
    }
    .stat-card {
        background: #242424;
        border-radius: 16px;
        padding: 25px 35px;
        text-align: center;
        border: 1px solid #333;
        min-width: 140px;
    }
    .stat-card:hover {
        border-color: #C41E3A;
        box-shadow: 0 4px 15px rgba(196, 30, 58, 0.2);
    }
    .stat-value {
        font-size: 2.2rem;
        font-weight: bold;
        color: #fff;
    }
    .stat-value-red { color: #C41E3A; }
    .stat-value-green { color: #28a745; }
    .stat-label {
        font-size: 0.9rem;
        color: #888;
        margin-top: 5px;
    }
    
    /* ===== SIDEBAR ===== */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1a1a1a 0%, #2d2d2d 100%);
    }
    [data-testid="stSidebar"] .stMarkdown h1,
    [data-testid="stSidebar"] .stMarkdown h2,
    [data-testid="stSidebar"] .stMarkdown h3 {
        color: #C41E3A;
    }
    
    /* ===== TABS ===== */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background: #1a1a1a;
        padding: 10px;
        border-radius: 12px;
    }
    .stTabs [data-baseweb="tab"] {
        background-color: #242424;
        border-radius: 10px;
        padding: 10px 20px;
        color: #888;
    }
    .stTabs [aria-selected="true"] {
        background-color: #C41E3A !important;
        color: white !important;
    }
    
    /* ===== BUTTONS ===== */
    .stButton > button {
        background: linear-gradient(90deg, #C41E3A, #E63950);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 10px 25px;
        font-weight: bold;
    }
    .stButton > button:hover {
        background: linear-gradient(90deg, #E63950, #C41E3A);
        box-shadow: 0 4px 15px rgba(196, 30, 58, 0.4);
    }
    
    /* ===== FILE UPLOADER ===== */
    [data-testid="stFileUploader"] {
        border: 2px dashed #C41E3A;
        border-radius: 12px;
        padding: 20px;
    }
</style>
""", unsafe_allow_html=True)

# Initialize
@st.cache_resource
def get_database():
    return AudioDatabase('data/audio_analysis.db')

db = get_database()

# Session state
if 'results' not in st.session_state:
    st.session_state.results = {}


def analyze_audio(audio_bytes: bytes, filename: str, thresholds: dict) -> dict:
    """Analyze a single audio file"""
    
    ext = filename.split('.')[-1].lower() if '.' in filename else 'wav'
    
    y, sr = load_from_bytes(audio_bytes, ext)
    audio_info = get_audio_info(y, sr)
    
    features = extract_all_features(y, sr)
    features.update(audio_info)
    
    chunks = split_into_chunks(y, sr)
    pauses = get_pauses(y, sr)
    
    features['num_chunks'] = len(chunks)
    features['num_pauses'] = len(pauses)
    
    if audio_info['duration'] > 0:
        total_pause = sum([p['duration'] for p in pauses])
        features['pause_ratio'] = total_pause / audio_info['duration']
    else:
        features['pause_ratio'] = 0
    
    chunks_data = []
    compressed_count = 0
    dr_threshold = thresholds.get('compression_dr_threshold', 12)
    crest_threshold = thresholds.get('compression_crest_threshold', 10)
    
    for i, chunk in enumerate(chunks):
        chunk_features = extract_chunk_features(chunk['audio'], sr)
        chunk_labels = generate_all_labels(chunk_features)
        
        dr = chunk_features.get('dynamic_range', 100)
        crest = chunk_features.get('crest_factor', 100)
        duration = chunk['duration']
        
        if duration < 0.3:
            is_compressed = crest < crest_threshold
        else:
            is_compressed = dr < dr_threshold
        
        if is_compressed:
            compressed_count += 1
        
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
            'is_compressed': is_compressed,
            'compression_label': 'COMPRESSED' if is_compressed else 'NATURAL',
            'speed_label': chunk_labels['speed']['label'],
            'attack_type': chunk_features.get('attack_type', 'unknown'),
            'rms_start': chunk_features.get('rms_start', 0),
            'rms_mid': chunk_features.get('rms_mid', 0),
            'rms_end': chunk_features.get('rms_end', 0),
            'envelope': chunk_features.get('envelope', [])
        })
    
    features['compressed_chunks'] = compressed_count
    
    required = thresholds.get('required_compressions', 2)
    scoring_mode = thresholds.get('scoring_mode', 'target')
    
    if scoring_mode == 'target':
        score = min(compressed_count / required, 1.0) * 100 if required > 0 else 0
    else:
        score = (compressed_count / len(chunks) * 100) if len(chunks) > 0 else 0
    
    features['compression_score'] = score
    features['required_compressions'] = required
    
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


def render_logo_header():
    """Render logo and header"""
    logo_b64 = get_logo_base64()
    
    if logo_b64:
        st.markdown(f"""
        <div class="logo-container">
            <img src="data:image/png;base64,{logo_b64}" alt="CHUNKS Logo">
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown('<h1 class="main-header">🎵 CHUNKS</h1>', unsafe_allow_html=True)
    
    st.markdown('<p class="sub-header">Audio Compression Analyzer</p>', unsafe_allow_html=True)


def render_score_card(score: float, compressed: int, required: int, total_chunks: int):
    """Render the main score card"""
    
    if score >= 100:
        color_class = "score-green"
        progress_class = "progress-green"
    elif score >= 50:
        color_class = "score-yellow"
        progress_class = "progress-yellow"
    else:
        color_class = "score-red"
        progress_class = "progress-red"
    
    st.markdown(f"""
    <div class="score-card">
        <div class="score-title">Compression Score</div>
        <div class="score-value {color_class}">{score:.0f}%</div>
        <div class="progress-container">
            <div class="progress-bar {progress_class}" style="width: {min(score, 100)}%"></div>
        </div>
        <div class="score-subtitle">
            Compressed: <strong>{compressed}</strong> / Required: <strong>{required}</strong>
            &nbsp;•&nbsp; Total Chunks: <strong>{total_chunks}</strong>
        </div>
    </div>
    """, unsafe_allow_html=True)


def render_chunks_visual(chunks: list):
    """Render visual chunks display - Fixed version using inline styles"""
    
    if not chunks:
        st.info("No chunks detected")
        return
    
    # Build HTML with inline styles (avoids CSS class conflicts)
    chunks_html = '<div style="display: flex; flex-wrap: wrap; gap: 10px; justify-content: center; padding: 20px; background: #1a1a1a; border-radius: 16px; margin: 15px 0;">'
    
    for chunk in chunks:
        if chunk['is_compressed']:
            # Compressed - Red
            bg_style = "background: linear-gradient(135deg, #C41E3A 0%, #E63950 100%);"
            shadow_style = "box-shadow: 0 4px 15px rgba(196, 30, 58, 0.5);"
            icon = "🔴"
        else:
            # Natural - Green
            bg_style = "background: linear-gradient(135deg, #28a745 0%, #34c759 100%);"
            shadow_style = "box-shadow: 0 4px 15px rgba(40, 167, 69, 0.5);"
            icon = "🟢"
        
        chunks_html += f"""
        <div style="
            width: 70px;
            height: 90px;
            border-radius: 12px;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            color: white;
            font-weight: bold;
            {bg_style}
            {shadow_style}
        ">
            <div style="font-size: 1.5rem;">{icon}</div>
            <div style="font-size: 1rem;">#{chunk['index']}</div>
            <div style="font-size: 0.7rem; opacity: 0.9;">{chunk['duration']:.2f}s</div>
        </div>
        """
    
    chunks_html += '</div>'
    
    st.markdown(chunks_html, unsafe_allow_html=True)


def render_stats_row(features: dict):
    """Render summary statistics"""
    
    compressed = features.get('compressed_chunks', 0)
    natural = features.get('num_chunks', 0) - compressed
    
    st.markdown(f"""
    <div class="stats-row">
        <div class="stat-card">
            <div class="stat-value">{features.get('num_chunks', 0)}</div>
            <div class="stat-label">📦 Total Chunks</div>
        </div>
        <div class="stat-card">
            <div class="stat-value stat-value-red">{compressed}</div>
            <div class="stat-label">🔴 Compressed</div>
        </div>
        <div class="stat-card">
            <div class="stat-value stat-value-green">{natural}</div>
            <div class="stat-label">🟢 Natural</div>
        </div>
        <div class="stat-card">
            <div class="stat-value">{features.get('num_pauses', 0)}</div>
            <div class="stat-label">⏸️ Pauses</div>
        </div>
        <div class="stat-card">
            <div class="stat-value">{features.get('duration', 0):.1f}s</div>
            <div class="stat-label">⏱️ Duration</div>
        </div>
    </div>
    """, unsafe_allow_html=True)


def render_chunk_details_tab(chunks: list, y: np.ndarray, sr: int):
    """Render chunk details in tab"""
    
    if not chunks:
        st.info("No chunks to display")
        return
    
    df = pd.DataFrame([{
        'Chunk': f"#{c['index']}",
        'Duration': f"{c['duration']:.2f}s",
        'Status': '🔴 Compressed' if c['is_compressed'] else '🟢 Natural',
        'DR (dB)': f"{c['dynamic_range']:.1f}",
        'Crest (dB)': f"{c['crest_factor']:.1f}",
        'Speed': c['speed_label'],
        'Attack': c['attack_type'].replace('_', ' ').title()
    } for c in chunks])
    
    st.dataframe(df, use_container_width=True, hide_index=True)
    
    st.subheader("🔍 Chunk Envelope Analysis")
    selected = st.selectbox(
        "Select chunk to view envelope:",
        options=range(len(chunks)),
        format_func=lambda x: f"Chunk #{x+1} - {'🔴 Compressed' if chunks[x]['is_compressed'] else '🟢 Natural'}"
    )
    
    chunk = chunks[selected]
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("RMS Start", f"{chunk['rms_start']:.4f}")
    with col2:
        st.metric("RMS Mid", f"{chunk['rms_mid']:.4f}")
    with col3:
        st.metric("RMS End", f"{chunk['rms_end']:.4f}")
    
    if chunk.get('envelope'):
        fig = create_envelope_chart(chunk['envelope'], f"Chunk #{chunk['index']} Attack Pattern")
        st.plotly_chart(fig, use_container_width=True)
        
        attack = chunk['attack_type']
        if attack == 'soft_start':
            st.warning("⚠️ **Soft→Strong**: Weak start, strong end - Sign of compression")
        elif attack == 'strong_start':
            st.success("✅ **Strong→Weak**: Strong start, natural fade - Natural speech")
        elif attack == 'flat':
            st.info("ℹ️ **Flat**: Consistent throughout - May be processed")
        else:
            st.info("ℹ️ **Variable**: Mixed pattern")


def render_charts_tab(y: np.ndarray, sr: int, features: dict):
    """Render visualization charts in tab"""
    
    col1, col2 = st.columns([3, 1])
    
    with col2:
        st.write("**Show/Hide Charts:**")
        show_waveform = st.checkbox("Waveform", value=True)
        show_spectrogram = st.checkbox("Spectrogram", value=True)
        show_pitch = st.checkbox("Pitch", value=True)
        show_intensity = st.checkbox("Intensity", value=True)
        show_centroid = st.checkbox("Centroid", value=False)
    
    with col1:
        fig = create_combined_chart(
            y, sr, features,
            show_waveform=show_waveform,
            show_spectrogram=show_spectrogram,
            show_pitch=show_pitch,
            show_intensity=show_intensity,
            show_centroid=show_centroid
        )
        st.plotly_chart(fig, use_container_width=True)


def render_metrics_tab(features: dict, labels: dict):
    """Render detailed metrics in tab"""
    
    st.subheader("🎚️ Compression")
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Dynamic Range", f"{features.get('dynamic_range', 0):.1f} dB")
    with col2:
        st.metric("Crest Factor", f"{features.get('crest_factor', 0):.1f} dB")
    with col3:
        st.metric("Compression Signs", features.get('compression_signs', 0))
    with col4:
        st.metric("Label", labels['compression']['label'])
    
    st.subheader("🏃 Speed")
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Onset Rate", f"{features.get('onset_rate', 0):.1f} /s")
    with col2:
        st.metric("Tempo", f"{features.get('tempo', 0):.0f} BPM")
    with col3:
        st.metric("Avg Interval", f"{features.get('avg_onset_interval', 0)*1000:.0f} ms")
    with col4:
        st.metric("Label", labels['speed']['label'])
    
    st.subheader("🎤 Pitch & Expression")
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("F0 Mean", f"{features.get('f0_mean', 0):.0f} Hz")
    with col2:
        st.metric("F0 Std", f"{features.get('f0_std', 0):.1f} Hz")
    with col3:
        st.metric("F0 Range", f"{features.get('f0_range', 0):.0f} Hz")
    with col4:
        st.metric("Variation", labels['pitch_variation']['label'])
    
    st.subheader("✨ Articulation")
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Spectral Clarity", f"{features.get('spectral_clarity', 0)*100:.0f}%")
    with col2:
        st.metric("HNR", f"{features.get('hnr', 0):.1f} dB")
    with col3:
        st.metric("Score", f"{features.get('articulation_score', 0)}/100")
    with col4:
        st.metric("Label", labels['articulation']['label'])
    
    st.subheader("😀 Emotion & Naturalness")
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Emotion", f"{labels['emotion']['icon']} {labels['emotion']['label']}")
    with col2:
        st.metric("Naturalness", f"{labels['naturalness']['score']}/100")
    with col3:
        st.metric("Harmonic Ratio", f"{features.get('harmonic_ratio', 0)*100:.0f}%")
    with col4:
        st.metric("Natural Signs", features.get('natural_signs', 0))


def render_comparison_table(results: dict):
    """Render comparison table for multiple files"""
    
    if len(results) < 2:
        return
    
    st.subheader("📊 Comparison")
    
    rows = []
    for filename, result in results.items():
        f = result['features']
        rows.append({
            'File': filename,
            'Score': f"{result['score']:.0f}%",
            'Chunks': f['num_chunks'],
            'Compressed': f['compressed_chunks'],
            'Duration': f"{f['duration']:.1f}s",
            'DR': f"{f['dynamic_range']:.1f}",
            'Speed': result['labels']['speed']['label']
        })
    
    df = pd.DataFrame(rows)
    st.dataframe(df, use_container_width=True, hide_index=True)


def main():
    """Main application"""
    
    # Header with logo
    render_logo_header()
    
    # Sidebar
    with st.sidebar:
        logo_path = os.path.join(os.path.dirname(__file__), 'assets', 'logo.png')
        if os.path.exists(logo_path):
            st.image(logo_path, width=150)
        
        st.header("⚙️ Quick Settings")
        
        thresholds = load_custom_thresholds()
        
        required = st.number_input(
            "Required Compressions",
            min_value=1,
            max_value=20,
            value=thresholds.get('required_compressions', 2),
            help="Number of compressed chunks needed for 100% score"
        )
        
        scoring_mode = st.radio(
            "Scoring Mode",
            options=['target', 'percentage'],
            index=0 if thresholds.get('scoring_mode', 'target') == 'target' else 1,
            format_func=lambda x: 'Target-based' if x == 'target' else 'Percentage',
            help="Target: reach required count for 100%. Percentage: compressed/total"
        )
        
        thresholds['required_compressions'] = required
        thresholds['scoring_mode'] = scoring_mode
        
        st.divider()
        
        dr_threshold = st.slider(
            "DR Threshold (dB)",
            min_value=5,
            max_value=25,
            value=int(thresholds.get('compression_dr_threshold', 12)),
            help="Chunks with DR below this are marked as compressed"
        )
        thresholds['compression_dr_threshold'] = dr_threshold
        
        st.divider()
        
        st.caption("📄 [Settings](Settings) | 📖 [Docs](Documentation) | 📜 [History](History)")
    
    # Main content
    st.subheader("📥 Input Audio")
    
    input_tab1, input_tab2 = st.tabs(["📁 Upload Files", "🎤 Record"])
    
    with input_tab1:
        uploaded_files = st.file_uploader(
            "Choose audio files",
            type=['wav', 'mp3', 'ogg', 'flac'],
            accept_multiple_files=True,
            label_visibility="collapsed"
        )
    
    with input_tab2:
        recorded_audio = st.audio_input("Click to record", label_visibility="collapsed")
    
    # Process inputs
    if uploaded_files or recorded_audio:
        
        with st.spinner("🔄 Analyzing..."):
            results = {}
            
            if uploaded_files:
                for file in uploaded_files:
                    audio_bytes = file.read()
                    result = analyze_audio(audio_bytes, file.name, thresholds)
                    results[file.name] = result
            
            if recorded_audio:
                audio_bytes = recorded_audio.read()
                result = analyze_audio(audio_bytes, "recording.wav", thresholds)
                results["recording.wav"] = result
            
            st.session_state.results = results
    
    # Display results
    if st.session_state.results:
        results = st.session_state.results
        
        if len(results) > 1:
            render_comparison_table(results)
            st.divider()
        
        for filename, result in results.items():
            
            if len(results) > 1:
                st.markdown(f"### 📁 {filename}")
            
            st.audio(result['y'], sample_rate=result['sr'])
            
            render_score_card(
                result['score'],
                result['features']['compressed_chunks'],
                result['features']['required_compressions'],
                result['features']['num_chunks']
            )
            
            render_stats_row(result['features'])
            
            st.subheader("📦 Chunks Overview")
            render_chunks_visual(result['chunks'])
            
            st.subheader("📋 Details")
            tab1, tab2, tab3 = st.tabs(["📦 Chunk Analysis", "📈 Charts", "📊 All Metrics"])
            
            with tab1:
                render_chunk_details_tab(result['chunks'], result['y'], result['sr'])
            
            with tab2:
                render_charts_tab(result['y'], result['sr'], result['features'])
            
            with tab3:
                render_metrics_tab(result['features'], result['labels'])
            
            if len(results) > 1:
                st.divider()
    
    else:
        st.markdown("""
        <div style="text-align: center; padding: 60px 20px; color: #666;">
            <h2>👆 Upload audio files or record to start analysis</h2>
            <p>Supports: WAV, MP3, OGG, FLAC</p>
        </div>
        """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()
