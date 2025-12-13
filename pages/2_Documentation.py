"""
DOCUMENTATION - Tài liệu hướng dẫn (Tiếng Việt)
Design: Swiss Minimalism
"""

import streamlit as st
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from styles import SWISS_CSS

st.set_page_config(page_title="Docs - CHUNKS", page_icon="📖", layout="wide")
st.markdown(SWISS_CSS, unsafe_allow_html=True)

st.markdown("""
<h1 style="font-size: 2rem; font-weight: 700; margin-bottom: 8px;">Tài liệu</h1>
<p style="color: #666; margin-bottom: 32px;">Giải thích các thông số phân tích</p>
""", unsafe_allow_html=True)

tab1, tab2, tab3, tab4, tab5 = st.tabs(["Tổng quan", "Compression", "Speed", "Pitch", "Signs"])

with tab1:
    st.markdown("""
    ## Tổng quan
    
    **CHUNKS** phân tích âm thanh để phát hiện nén âm (compression).
    
    ### Quy trình
    
    1. **Load** → Đọc file audio
    2. **Split** → Tách thành chunks dựa trên khoảng lặng
    3. **Analyze** → Phân tích từng chunk
    4. **Classify** → Phân loại: Hard / Light / Natural
    5. **Score** → Tính điểm
    
    ### Phân loại
    
    | Level | Màu | Điều kiện |
    |-------|-----|-----------|
    | **Hard** | 🔴 | DR < 12 dB |
    | **Light** | 🟡 | DR < 18 dB |
    | **Natural** | 🟢 | DR ≥ 18 dB |
    
    ### Công thức điểm
    
    ```
    Effective = Hard × 100% + Light × Weight%
    Score = min(Effective / Required, 100%)
    ```
    """)

with tab2:
    st.markdown("""
    ## Compression (Nén âm)
    
    ### Dynamic Range (DR)
    
    **Định nghĩa**: Chênh lệch giữa âm to nhất và nhỏ nhất
    
    ```
    DR = Max(RMS_dB) - Min(RMS_dB)
    ```
    
    | DR | Phân loại |
    |----|-----------|
    | < 6 dB | Nén nặng |
    | 6-12 dB | Nén vừa |
    | 12-18 dB | Nén nhẹ |
    | > 18 dB | Tự nhiên |
    
    ### Crest Factor
    
    **Định nghĩa**: Tỉ lệ Peak / RMS
    
    ```
    CF = 20 × log₁₀(Peak / RMS)
    ```
    
    Dùng cho chunks ngắn (< 300ms).
    
    ### Ví dụ
    
    ```
    Tự nhiên:  ████░░░░████████░░░░░████
    Đã nén:    ██████████████████████████
    ```
    """)

with tab3:
    st.markdown("""
    ## Speed (Tốc độ)
    
    ### Onset Rate
    
    **Định nghĩa**: Số onset (điểm bắt đầu âm) mỗi giây
    
    | Onset Rate | Phân loại |
    |------------|-----------|
    | < 2.5 /s | Rất chậm |
    | 2.5-4 /s | Chậm |
    | 4-6 /s | Bình thường |
    | > 6 /s | Nhanh |
    
    ### Phát hiện giãn âm
    
    Khi:
    - Onset Rate < 3 /s
    - F0 Std < 10 Hz
    
    → Có thể là audio đã bị giãn (stretched)
    """)

with tab4:
    st.markdown("""
    ## Pitch (Cao độ)
    
    ### F0 Mean
    
    | F0 | Phân loại |
    |----|-----------|
    | < 120 Hz | Nam trầm |
    | 120-165 Hz | Trung |
    | 165-200 Hz | Nữ |
    | > 200 Hz | Nữ cao |
    
    ### F0 Std (Biến thiên)
    
    | Std | Phân loại |
    |-----|-----------|
    | < 8 Hz | Rất monotone |
    | 8-20 Hz | Monotone |
    | 20-40 Hz | Bình thường |
    | > 40 Hz | Biểu cảm |
    """)

with tab5:
    st.markdown("""
    ## Compression Signs
    
    5 dấu hiệu nhận biết nén âm:
    
    | Sign | Điều kiện | Ý nghĩa |
    |------|-----------|---------|
    | 📉 **Weak Start** | RMS đầu < 50% giữa | Nén tăng dần |
    | 📈 **Strong End** | RMS cuối > 90% giữa | Sustain không tự nhiên |
    | ➖ **Flat Envelope** | Std < 0.15 | Đã xử lý nặng |
    | 📊 **Increasing** | Năng lượng tăng | Artifact của nén |
    | 🎚️ **Low DR** | DR < threshold | Đã nén |
    
    ### Đánh giá
    
    - **0-1 signs**: Tự nhiên
    - **2 signs**: Có thể nén
    - **3+ signs**: Nhiều khả năng nén
    """)
