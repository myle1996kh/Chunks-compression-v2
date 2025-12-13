# 🎵 Audio Analyzer v2

Streamlit application for audio analysis with focus on **compression detection** and **scoring**.

## ✨ New in v2

- **Simplified UI** - Focus on compression scoring
- **Visual Chunks** - See 🔴/🟢 for each chunk at a glance
- **Score Card** - Beautiful progress-based scoring
- **Dynamic Settings** - Customize all thresholds
- **Vietnamese Docs** - Full documentation in Vietnamese
- **Multi-page App** - Organized with tabs and pages

## 🚀 Quick Start

```bash
cd audio_analyzer_v2
pip install -r requirements.txt
streamlit run app.py
```

## 📱 Pages

| Page | Description |
|------|-------------|
| 🏠 **Home** | Main analysis page |
| ⚙️ **Settings** | Configure thresholds |
| 📖 **Documentation** | Vietnamese docs |
| 📜 **History** | View past analyses |

## 🎯 Scoring System

### Target-based Mode (Default)
```
Score = min(compressed_chunks / required, 1) × 100%
```

Example: Required = 2
- 0 compressed → 0%
- 1 compressed → 50%
- 2+ compressed → 100% ✓

### Percentage Mode
```
Score = compressed_chunks / total_chunks × 100%
```

## 📊 Features

### Input
- Upload multiple files (WAV, MP3, OGG, FLAC)
- Record audio directly

### Analysis
- Compression detection per chunk
- Speed analysis
- Pitch & expression
- Articulation clarity
- Emotion estimation

### Output
- Score card with progress bar
- Visual chunk status (🔴/🟢)
- Detailed tabs:
  - Chunk Analysis
  - Charts (Waveform, Spectrogram, Pitch, Intensity)
  - All Metrics

## ⚙️ Customizable Thresholds

| Category | Settings |
|----------|----------|
| **Scoring** | Required compressions, Mode |
| **Compression** | DR threshold, Crest factor |
| **Speed** | Onset rate thresholds |
| **Pitch** | F0 variation, level |
| **Articulation** | Clarity, HNR thresholds |
| **Attack** | Pattern detection ratios |

## 📁 Project Structure

```
audio_analyzer_v2/
├── app.py                  # Main app (Home)
├── requirements.txt
├── pages/
│   ├── 1_Settings.py       # Thresholds config
│   ├── 2_Documentation.py  # Vietnamese docs
│   └── 3_History.py        # Analysis history
├── core/
│   ├── audio_loader.py
│   ├── feature_extractor.py
│   ├── labeler.py
│   └── database.py
├── visualization/
│   └── charts.py
├── config/
│   ├── thresholds.py
│   └── labels.py
└── data/
    ├── audio_analysis.db   # SQLite database
    └── custom_thresholds.json
```

## 📖 Documentation

Full Vietnamese documentation available in the **Documentation** page, covering:

- Tổng quan hệ thống
- Compression (Nén âm)
- Speed (Tốc độ)
- Pitch (Cao độ)
- Articulation (Phát âm)
- Attack Pattern (Mẫu tấn công)
- Emotion (Cảm xúc)
- Cách tính điểm

## License

MIT
