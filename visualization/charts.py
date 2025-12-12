"""
CHARTS
Visualization functions using Plotly for interactive charts
"""

import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np
import librosa
from typing import Dict, List, Optional


def create_waveform_chart(y: np.ndarray, sr: int, title: str = "Waveform") -> go.Figure:
    """Create waveform chart"""
    times = np.linspace(0, len(y) / sr, len(y))
    
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=times, y=y,
        mode='lines',
        line=dict(color='#1DB954', width=0.5),
        name='Waveform'
    ))
    
    fig.update_layout(
        title=title,
        xaxis_title='Time (s)',
        yaxis_title='Amplitude',
        template='plotly_dark',
        height=200,
        margin=dict(l=50, r=20, t=40, b=40)
    )
    
    return fig


def create_spectrogram_chart(y: np.ndarray, sr: int, title: str = "Mel Spectrogram") -> go.Figure:
    """Create mel spectrogram chart"""
    mel = librosa.feature.melspectrogram(y=y, sr=sr, n_mels=128)
    mel_db = librosa.power_to_db(mel, ref=np.max)
    
    times = librosa.times_like(mel_db, sr=sr)
    freqs = librosa.mel_frequencies(n_mels=128)
    
    fig = go.Figure()
    fig.add_trace(go.Heatmap(
        z=mel_db,
        x=times,
        y=freqs,
        colorscale='Magma',
        showscale=True,
        colorbar=dict(title='dB')
    ))
    
    fig.update_layout(
        title=title,
        xaxis_title='Time (s)',
        yaxis_title='Frequency (Hz)',
        yaxis_type='log',
        template='plotly_dark',
        height=250,
        margin=dict(l=50, r=20, t=40, b=40)
    )
    
    return fig


def create_pitch_chart(f0: np.ndarray, sr: int, f0_mean: float, 
                       title: str = "Pitch (F0)") -> go.Figure:
    """Create pitch contour chart"""
    times = librosa.times_like(f0, sr=sr)
    
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=times, y=f0,
        mode='lines+markers',
        line=dict(color='#FF6B6B', width=1),
        marker=dict(size=2),
        name='F0'
    ))
    
    # Add mean line
    fig.add_hline(y=f0_mean, line_dash="dash", line_color="yellow",
                  annotation_text=f"Mean: {f0_mean:.0f} Hz")
    
    fig.update_layout(
        title=f"{title} (Mean: {f0_mean:.0f} Hz)",
        xaxis_title='Time (s)',
        yaxis_title='F0 (Hz)',
        yaxis_range=[50, 400],
        template='plotly_dark',
        height=200,
        margin=dict(l=50, r=20, t=40, b=40)
    )
    
    return fig


def create_intensity_chart(rms: np.ndarray, sr: int, dynamic_range: float,
                           title: str = "Intensity") -> go.Figure:
    """Create intensity/RMS chart"""
    rms_db = librosa.amplitude_to_db(rms + 1e-10, ref=np.max)
    times = librosa.times_like(rms, sr=sr)
    
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=times, y=rms_db,
        mode='lines',
        fill='tozeroy',
        line=dict(color='#4ECDC4', width=1),
        fillcolor='rgba(78, 205, 196, 0.3)',
        name='Intensity'
    ))
    
    # Add mean line
    mean_db = np.mean(rms_db)
    fig.add_hline(y=mean_db, line_dash="dash", line_color="red",
                  annotation_text=f"Mean: {mean_db:.1f} dB")
    
    fig.update_layout(
        title=f"{title} (DR: {dynamic_range:.1f} dB)",
        xaxis_title='Time (s)',
        yaxis_title='dB',
        template='plotly_dark',
        height=200,
        margin=dict(l=50, r=20, t=40, b=40)
    )
    
    return fig


def create_centroid_chart(centroid: np.ndarray, sr: int, centroid_mean: float,
                          title: str = "Spectral Centroid") -> go.Figure:
    """Create spectral centroid chart"""
    times = librosa.times_like(centroid, sr=sr)
    
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=times, y=centroid,
        mode='lines',
        line=dict(color='#A855F7', width=1),
        name='Centroid'
    ))
    
    fig.add_hline(y=centroid_mean, line_dash="dash", line_color="yellow",
                  annotation_text=f"Mean: {centroid_mean:.0f} Hz")
    
    fig.update_layout(
        title=f"{title} (Mean: {centroid_mean:.0f} Hz)",
        xaxis_title='Time (s)',
        yaxis_title='Hz',
        template='plotly_dark',
        height=200,
        margin=dict(l=50, r=20, t=40, b=40)
    )
    
    return fig


def create_envelope_chart(envelope: List[float], title: str = "Attack Envelope") -> go.Figure:
    """Create envelope visualization for attack pattern"""
    segments = list(range(1, len(envelope) + 1))
    
    # Color based on value
    colors = ['#FF6B6B' if v > 0.7 else '#FFE66D' if v > 0.4 else '#4ECDC4' 
              for v in envelope]
    
    fig = go.Figure()
    fig.add_trace(go.Bar(
        x=segments, y=envelope,
        marker_color=colors,
        name='Envelope'
    ))
    
    fig.update_layout(
        title=title,
        xaxis_title='Segment (Start → End)',
        yaxis_title='Normalized RMS',
        yaxis_range=[0, 1.1],
        template='plotly_dark',
        height=200,
        margin=dict(l=50, r=20, t=40, b=40)
    )
    
    return fig


def create_combined_chart(y: np.ndarray, sr: int, features: Dict,
                          show_waveform: bool = True,
                          show_spectrogram: bool = True,
                          show_pitch: bool = True,
                          show_intensity: bool = True,
                          show_centroid: bool = True) -> go.Figure:
    """Create combined chart with toggleable components"""
    
    # Count visible charts
    visible_charts = sum([show_waveform, show_spectrogram, show_pitch, 
                          show_intensity, show_centroid])
    
    if visible_charts == 0:
        fig = go.Figure()
        fig.add_annotation(text="No charts selected", 
                          xref="paper", yref="paper",
                          x=0.5, y=0.5, showarrow=False,
                          font=dict(size=20))
        return fig
    
    # Create subplot titles
    titles = []
    if show_waveform:
        titles.append("Waveform")
    if show_spectrogram:
        titles.append("Mel Spectrogram")
    if show_pitch:
        titles.append(f"Pitch (Mean: {features.get('f0_mean', 0):.0f} Hz)")
    if show_intensity:
        titles.append(f"Intensity (DR: {features.get('dynamic_range', 0):.1f} dB)")
    if show_centroid:
        titles.append(f"Spectral Centroid (Mean: {features.get('spectral_centroid_mean', 0):.0f} Hz)")
    
    # Calculate row heights
    row_heights = []
    if show_waveform:
        row_heights.append(0.15)
    if show_spectrogram:
        row_heights.append(0.25)
    if show_pitch:
        row_heights.append(0.2)
    if show_intensity:
        row_heights.append(0.2)
    if show_centroid:
        row_heights.append(0.2)
    
    # Normalize heights
    total = sum(row_heights)
    row_heights = [h/total for h in row_heights]
    
    fig = make_subplots(
        rows=visible_charts, cols=1,
        subplot_titles=titles,
        row_heights=row_heights,
        vertical_spacing=0.08
    )
    
    times_audio = np.linspace(0, len(y) / sr, len(y))
    row = 1
    
    # Waveform
    if show_waveform:
        fig.add_trace(
            go.Scatter(x=times_audio, y=y, mode='lines',
                      line=dict(color='#1DB954', width=0.5), name='Waveform'),
            row=row, col=1
        )
        row += 1
    
    # Spectrogram
    if show_spectrogram:
        mel = librosa.feature.melspectrogram(y=y, sr=sr, n_mels=64)
        mel_db = librosa.power_to_db(mel, ref=np.max)
        times_mel = librosa.times_like(mel_db, sr=sr)
        freqs = librosa.mel_frequencies(n_mels=64)
        
        fig.add_trace(
            go.Heatmap(z=mel_db, x=times_mel, y=freqs,
                      colorscale='Magma', showscale=False),
            row=row, col=1
        )
        fig.update_yaxes(type='log', row=row, col=1)
        row += 1
    
    # Pitch
    if show_pitch:
        f0 = features.get('f0', np.array([]))
        if len(f0) > 0:
            times_f0 = librosa.times_like(f0, sr=sr)
            fig.add_trace(
                go.Scatter(x=times_f0, y=f0, mode='lines+markers',
                          line=dict(color='#FF6B6B', width=1),
                          marker=dict(size=2), name='Pitch'),
                row=row, col=1
            )
            fig.update_yaxes(range=[50, 400], row=row, col=1)
        row += 1
    
    # Intensity
    if show_intensity:
        rms = features.get('rms', np.array([]))
        if len(rms) > 0:
            rms_db = librosa.amplitude_to_db(rms + 1e-10, ref=np.max)
            times_rms = librosa.times_like(rms, sr=sr)
            fig.add_trace(
                go.Scatter(x=times_rms, y=rms_db, mode='lines',
                          fill='tozeroy', line=dict(color='#4ECDC4', width=1),
                          fillcolor='rgba(78, 205, 196, 0.3)', name='Intensity'),
                row=row, col=1
            )
        row += 1
    
    # Centroid
    if show_centroid:
        centroid = features.get('spectral_centroid', np.array([]))
        if len(centroid) > 0:
            times_cent = librosa.times_like(centroid, sr=sr)
            fig.add_trace(
                go.Scatter(x=times_cent, y=centroid, mode='lines',
                          line=dict(color='#A855F7', width=1), name='Centroid'),
                row=row, col=1
            )
    
    fig.update_layout(
        template='plotly_dark',
        height=150 * visible_charts + 100,
        showlegend=False,
        margin=dict(l=60, r=20, t=60, b=40)
    )
    
    return fig


def create_comparison_chart(all_features: Dict[str, Dict], metric: str, 
                           title: str = None) -> go.Figure:
    """Create comparison bar chart for multiple files"""
    
    filenames = list(all_features.keys())
    values = [all_features[f].get(metric, 0) for f in filenames]
    
    fig = go.Figure()
    fig.add_trace(go.Bar(
        x=filenames, y=values,
        marker_color=['#1DB954', '#FF6B6B', '#4ECDC4', '#A855F7', '#FFE66D'][:len(filenames)],
        text=[f"{v:.2f}" for v in values],
        textposition='auto'
    ))
    
    fig.update_layout(
        title=title or metric.replace('_', ' ').title(),
        xaxis_title='File',
        yaxis_title='Value',
        template='plotly_dark',
        height=300,
        margin=dict(l=50, r=20, t=40, b=40)
    )
    
    return fig
