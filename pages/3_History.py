"""
HISTORY PAGE
View and manage analysis history
"""

import streamlit as st
import pandas as pd
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core.database import AudioDatabase

st.set_page_config(
    page_title="History - Audio Analyzer",
    page_icon="📜",
    layout="wide"
)

# Initialize database
@st.cache_resource
def get_database():
    return AudioDatabase('data/audio_analysis.db')

db = get_database()

st.title("📜 Analysis History")
st.markdown("View and manage past analysis results")

# Controls
col1, col2, col3 = st.columns([1, 1, 2])

with col1:
    limit = st.selectbox("Show entries:", [10, 25, 50, 100], index=1)

with col2:
    if st.button("🔄 Refresh", use_container_width=True):
        st.rerun()

with col3:
    if st.button("🗑️ Clear All History", type="secondary"):
        if st.session_state.get('confirm_clear', False):
            db.clear_all()
            st.success("✅ History cleared!")
            st.session_state.confirm_clear = False
            st.rerun()
        else:
            st.session_state.confirm_clear = True
            st.warning("⚠️ Click again to confirm deletion")

st.markdown("---")

# Get history
history = db.get_all_analyses(limit=limit)

if history:
    # Summary stats
    total = len(history)
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Total Analyses", total)
    with col2:
        avg_duration = sum(h['duration'] for h in history) / total
        st.metric("Avg Duration", f"{avg_duration:.1f}s")
    with col3:
        avg_dr = sum(h['dynamic_range'] for h in history) / total
        st.metric("Avg DR", f"{avg_dr:.1f} dB")
    with col4:
        total_compressed = sum(h['compressed_chunks'] for h in history)
        st.metric("Total Compressed", total_compressed)
    
    st.markdown("---")
    
    # Table view
    st.subheader("📋 Analysis Records")
    
    df = pd.DataFrame([{
        'ID': h['id'],
        'File': h['filename'],
        'Date': h['created_at'][:19] if h['created_at'] else 'N/A',
        'Duration': f"{h['duration']:.2f}s",
        'Chunks': h['num_chunks'],
        'Compressed': h['compressed_chunks'],
        'DR (dB)': f"{h['dynamic_range']:.1f}",
        'Tags': ' | '.join(h.get('tags', [])[:3])
    } for h in history])
    
    st.dataframe(df, use_container_width=True, hide_index=True)
    
    # Detail view
    st.markdown("---")
    st.subheader("🔍 View Details")
    
    selected_id = st.selectbox(
        "Select analysis to view:",
        options=[h['id'] for h in history],
        format_func=lambda x: f"#{x} - {next(h['filename'] for h in history if h['id'] == x)}"
    )
    
    if selected_id:
        detail = db.get_analysis(selected_id)
        
        if detail:
            st.markdown(f"### 📁 {detail['filename']}")
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("**Basic Info:**")
                st.write(f"- Duration: {detail['duration']:.2f}s")
                st.write(f"- Sample Rate: {detail['sample_rate']} Hz")
                st.write(f"- Chunks: {detail['num_chunks']}")
                st.write(f"- Pauses: {detail['num_pauses']}")
            
            with col2:
                st.markdown("**Compression:**")
                st.write(f"- Dynamic Range: {detail['dynamic_range']:.1f} dB")
                st.write(f"- Crest Factor: {detail['crest_factor']:.1f} dB")
                st.write(f"- Compressed Chunks: {detail['compressed_chunks']}")
                st.write(f"- Attack Type: {detail['attack_type']}")
            
            # Labels
            st.markdown("**Labels:**")
            labels = detail.get('labels', {})
            if labels:
                label_cols = st.columns(5)
                label_items = [
                    ('Compression', labels.get('compression', {})),
                    ('Speed', labels.get('speed', {})),
                    ('Articulation', labels.get('articulation', {})),
                    ('Emotion', labels.get('emotion', {})),
                    ('Naturalness', labels.get('naturalness', {}))
                ]
                
                for i, (name, lbl) in enumerate(label_items):
                    with label_cols[i]:
                        if lbl:
                            st.markdown(f"**{name}**")
                            st.write(f"{lbl.get('icon', '')} {lbl.get('label', 'N/A')}")
            
            # Tags
            tags = detail.get('tags', [])
            if tags:
                st.markdown("**Tags:** " + " | ".join([f"`{t}`" for t in tags]))
            
            # Chunks detail
            chunks = detail.get('chunks', [])
            if chunks:
                st.markdown("---")
                st.markdown("**Chunk Details:**")
                
                chunk_df = pd.DataFrame([{
                    'Chunk': c['chunk_index'],
                    'Duration': f"{c['duration']:.2f}s",
                    'Compressed': '🔴 Yes' if c['is_compressed'] else '🟢 No',
                    'DR (dB)': f"{c['dynamic_range']:.1f}",
                    'Speed': c['speed_label'],
                    'Attack': c['attack_type']
                } for c in chunks])
                
                st.dataframe(chunk_df, use_container_width=True, hide_index=True)
            
            # Delete button
            st.markdown("---")
            if st.button(f"🗑️ Delete Analysis #{selected_id}"):
                db.delete_analysis(selected_id)
                st.success("Deleted!")
                st.rerun()

else:
    st.info("📭 No analysis history yet. Go to Home to analyze some audio!")
    
    st.markdown("""
    ### How to get started:
    
    1. Go to **Home** page
    2. Upload audio file(s) or record audio
    3. View analysis results
    4. Results are automatically saved here
    """)

# Footer
st.markdown("---")
st.caption("💾 Data is stored locally in SQLite database")
