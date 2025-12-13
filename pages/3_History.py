"""
HISTORY - Analysis History
Design: Swiss Minimalism
"""

import streamlit as st
import pandas as pd
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from styles import SWISS_CSS
from core.database import AudioDatabase

st.set_page_config(page_title="History - CHUNKS", page_icon="📜", layout="wide")
st.markdown(SWISS_CSS, unsafe_allow_html=True)

@st.cache_resource
def get_database():
    return AudioDatabase('data/audio_analysis.db')

db = get_database()

st.markdown("""
<h1 style="font-size: 2rem; font-weight: 700; margin-bottom: 8px;">History</h1>
<p style="color: #666; margin-bottom: 32px;">Past analysis results</p>
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns([1, 1, 3])
with col1:
    limit = st.selectbox("Show:", [10, 25, 50, 100], index=1)
with col2:
    if st.button("🔄 Refresh"):
        st.rerun()
with col3:
    if st.button("🗑️ Clear All"):
        db.clear_all()
        st.success("Cleared!")
        st.rerun()

history = db.get_all_analyses(limit=limit)

if history:
    # Stats
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total", len(history))
    col2.metric("Avg Duration", f"{sum(h['duration'] for h in history)/len(history):.1f}s")
    col3.metric("Avg DR", f"{sum(h['dynamic_range'] for h in history)/len(history):.1f} dB")
    col4.metric("Total Compressed", sum(h['compressed_chunks'] for h in history))
    
    st.markdown("---")
    
    # Table
    df = pd.DataFrame([{
        'ID': h['id'],
        'File': h['filename'],
        'Date': h['created_at'][:16] if h['created_at'] else '-',
        'Duration': f"{h['duration']:.1f}s",
        'Chunks': h['num_chunks'],
        'Compressed': h['compressed_chunks'],
        'DR': f"{h['dynamic_range']:.1f}",
    } for h in history])
    
    st.dataframe(df, use_container_width=True, hide_index=True)
    
    # Detail view
    st.markdown("---")
    st.markdown("### Details")
    
    selected = st.selectbox(
        "Select:",
        [h['id'] for h in history],
        format_func=lambda x: f"#{x} - {next(h['filename'] for h in history if h['id'] == x)}"
    )
    
    if selected:
        detail = db.get_analysis(selected)
        if detail:
            col1, col2 = st.columns(2)
            with col1:
                st.write(f"**File:** {detail['filename']}")
                st.write(f"**Duration:** {detail['duration']:.2f}s")
                st.write(f"**Chunks:** {detail['num_chunks']}")
            with col2:
                st.write(f"**DR:** {detail['dynamic_range']:.1f} dB")
                st.write(f"**Crest:** {detail['crest_factor']:.1f} dB")
                st.write(f"**Compressed:** {detail['compressed_chunks']}")
            
            if st.button(f"Delete #{selected}"):
                db.delete_analysis(selected)
                st.rerun()
else:
    st.info("No history yet. Analyze some audio!")
