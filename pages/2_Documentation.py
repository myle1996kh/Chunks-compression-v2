"""
DOCUMENTATION PAGE
Giải thích các thông số phân tích âm thanh (Tiếng Việt)
"""

import streamlit as st

st.set_page_config(
    page_title="Documentation - Audio Analyzer",
    page_icon="📖",
    layout="wide"
)

st.title("📖 Tài liệu hướng dẫn")
st.markdown("*Giải thích chi tiết các thông số phân tích âm thanh*")

# Navigation
sections = [
    "Tổng quan",
    "Compression (Nén âm)",
    "Speed (Tốc độ)",
    "Pitch (Cao độ)",
    "Articulation (Phát âm)",
    "Attack Pattern (Mẫu tấn công)",
    "Emotion (Cảm xúc)",
    "Cách tính điểm"
]

selected = st.selectbox("Chọn mục:", sections)

st.markdown("---")

if selected == "Tổng quan":
    st.header("🎯 Tổng quan hệ thống")
    
    st.markdown("""
    ### Mục đích
    
    Hệ thống phân tích âm thanh này được thiết kế để:
    
    1. **Phát hiện nén âm** (Audio Compression)
       - Xác định các đoạn âm thanh đã bị xử lý/nén
       - Phân biệt giữa âm thanh tự nhiên và đã qua xử lý
    
    2. **Đánh giá chất lượng giọng nói**
       - Tốc độ nói (nhanh/chậm)
       - Độ biểu cảm (monotone hay có cảm xúc)
       - Độ rõ ràng phát âm
    
    3. **Chấm điểm tự động**
       - Dựa trên số lần nén âm
       - Có thể tùy chỉnh ngưỡng
    
    ### Quy trình xử lý
    
    ```
    Audio Input → Tách Chunks → Phân tích Features → Gán nhãn → Tính điểm
    ```
    
    ### Các bước phân tích
    
    | Bước | Mô tả |
    |------|-------|
    | 1. Load audio | Đọc file âm thanh |
    | 2. Split chunks | Tách thành các đoạn dựa trên khoảng lặng |
    | 3. Extract features | Trích xuất các thông số âm thanh |
    | 4. Analyze | Phân tích từng chunk |
    | 5. Label | Gán nhãn (compressed/natural) |
    | 6. Score | Tính điểm tổng |
    """)
    
    st.info("""
    💡 **Mẹo sử dụng:**
    - Upload file WAV hoặc MP3
    - Hoặc ghi âm trực tiếp
    - Điều chỉnh ngưỡng trong Settings để phù hợp với nhu cầu
    """)

elif selected == "Compression (Nén âm)":
    st.header("🎚️ Compression - Nén âm")
    
    st.markdown("""
    ### Nén âm là gì?
    
    **Nén âm (Audio Compression)** là quá trình giảm khoảng cách giữa âm thanh to nhất và nhỏ nhất trong một đoạn audio. Điều này làm cho:
    - Âm thanh nghe "đều" hơn
    - Mất đi sự tự nhiên
    - Giảm dynamic range
    
    ### Các thông số đo nén âm
    
    #### 1. Dynamic Range (DR)
    
    **Định nghĩa**: Độ chênh lệch giữa điểm to nhất và nhỏ nhất
    
    **Công thức**: `DR = Max(RMS_dB) - Min(RMS_dB)`
    
    | Dynamic Range | Phân loại | Ý nghĩa |
    |---------------|-----------|---------|
    | < 6 dB | 🔴 Nén nặng | Âm thanh bị san phẳng, mất chi tiết |
    | 6-12 dB | 🟡 Nén vừa | Có xử lý, khá đều |
    | 12-20 dB | 🟢 Nén nhẹ | Xử lý nhẹ, giữ dynamic |
    | > 20 dB | ⚪ Tự nhiên | Không nén, biến thiên tự nhiên |
    
    #### 2. Crest Factor
    
    **Định nghĩa**: Tỉ lệ giữa Peak và RMS
    
    **Công thức**: `CF = 20 × log₁₀(Peak / RMS)`
    
    **Dùng khi**: Chunk ngắn (< 300ms) không đủ sample để tính DR chính xác
    
    | Crest Factor | Phân loại |
    |--------------|-----------|
    | < 10 dB | Đã nén |
    | 10-14 dB | Không chắc chắn |
    | > 14 dB | Tự nhiên |
    
    ### Ví dụ trực quan
    
    ```
    Âm thanh TỰ NHIÊN:
    ████████░░░░░░░░░░████████████░░░░░░░████
    (Có đỉnh cao, có đoạn thấp)
    
    Âm thanh ĐÃ NÉN:
    ██████████████████████████████████████████
    (Đều đều, không có sự chênh lệch)
    ```
    """)
    
    st.warning("""
    ⚠️ **Lưu ý quan trọng:**
    - DR thấp không phải lúc nào cũng là "xấu" - có thể do cố ý trong production
    - Cần kết hợp với Attack Pattern để đánh giá chính xác hơn
    """)

elif selected == "Speed (Tốc độ)":
    st.header("🏃 Speed - Tốc độ nói")
    
    st.markdown("""
    ### Onset Rate là gì?
    
    **Onset Rate** là số lượng "sự kiện âm thanh" (onset) mỗi giây. Trong ngữ cảnh giọng nói, nó tương đương với số âm tiết/giây.
    
    **Cách tính**: Đếm số onset (điểm bắt đầu âm thanh) ÷ thời lượng
    
    ### Phân loại tốc độ
    
    | Onset Rate | Phân loại | Mô tả | Ví dụ |
    |------------|-----------|-------|-------|
    | < 2.5 /s | 🐢 Rất chậm | Kéo dài từng từ | Giãn âm, đọc chậm |
    | 2.5-4 /s | 🚶 Chậm | Từ tốn, rõ ràng | Thuyết trình |
    | 4-6 /s | 🏃 Bình thường | Hội thoại | Nói chuyện thường |
    | > 6 /s | 🐇 Nhanh | Liến thoắng | Nói nhanh, hấp tấp |
    
    ### Phát hiện GIÃN ÂM
    
    Khi:
    - Onset Rate < 3 /s **VÀ**
    - F0 Std < 10 Hz (monotone)
    
    → Có thể là âm thanh đã bị **giãn (stretched)**
    
    ### Các yếu tố ảnh hưởng
    
    | Yếu tố | Ảnh hưởng |
    |--------|-----------|
    | Ngôn ngữ | Tiếng Việt ~4-5/s, Tiếng Anh ~3-4/s |
    | Cảm xúc | Vui → nhanh, Buồn → chậm |
    | Context | Thuyết trình → chậm, Chat → nhanh |
    | Nội dung | Đọc số → chậm, Câu chuyện → nhanh |
    """)

elif selected == "Pitch (Cao độ)":
    st.header("🎤 Pitch - Cao độ")
    
    st.markdown("""
    ### F0 (Fundamental Frequency) là gì?
    
    **F0** là tần số cơ bản của giọng nói, quyết định "độ cao" của giọng.
    
    ### Các thông số Pitch
    
    #### 1. F0 Mean (Trung bình)
    
    Xác định giọng nam/nữ:
    
    | F0 Mean | Phân loại |
    |---------|-----------|
    | < 120 Hz | 🔈 Giọng nam trầm |
    | 120-165 Hz | 🔉 Giọng nam/nữ trung |
    | 165-200 Hz | 🔊 Giọng nữ |
    | > 200 Hz | 📣 Giọng nữ cao / Trẻ em |
    
    #### 2. F0 Std (Độ lệch chuẩn)
    
    Đo mức độ biến thiên pitch - thể hiện cảm xúc:
    
    | F0 Std | Phân loại | Mô tả |
    |--------|-----------|-------|
    | < 8 Hz | 📢 Rất monotone | Giọng phẳng như robot |
    | 8-20 Hz | 😐 Monotone | Ít lên xuống, thiếu cảm xúc |
    | 20-40 Hz | 🎭 Bình thường | Nhấn nhá tự nhiên |
    | > 40 Hz | 🎪 Rất biểu cảm | Nhiều cảm xúc, drama |
    
    #### 3. F0 Range
    
    Phạm vi pitch = F0 Max - F0 Min
    
    - Range cao → Giọng nói đa dạng
    - Range thấp → Giọng nói đơn điệu
    
    ### Ứng dụng
    
    | Mục đích | Chỉ số cần quan tâm |
    |----------|---------------------|
    | Phát hiện giãn âm | F0 Std thấp (< 10 Hz) |
    | Đánh giá cảm xúc | F0 Std + F0 Mean |
    | Xác định giới tính | F0 Mean |
    """)

elif selected == "Articulation (Phát âm)":
    st.header("✨ Articulation - Độ rõ ràng phát âm")
    
    st.markdown("""
    ### Các thông số đo độ rõ âm
    
    #### 1. Spectral Clarity
    
    **Định nghĩa**: Tỉ lệ năng lượng trong vùng speech (300-3400 Hz)
    
    **Công thức**: `SC = Energy(300-3400Hz) / Total Energy`
    
    | Spectral Clarity | Phân loại |
    |------------------|-----------|
    | > 70% | ☀️ Rõ ràng |
    | 50-70% | 🌤️ Khá rõ |
    | < 50% | 🌫️ Không rõ |
    
    #### 2. HNR (Harmonic-to-Noise Ratio)
    
    **Định nghĩa**: Tỉ lệ harmonic (giọng) / noise (nhiễu)
    
    **Công thức**: `HNR = 10 × log₁₀(Harmonic² / Noise²)`
    
    | HNR | Phân loại | Ý nghĩa |
    |-----|-----------|---------|
    | > 15 dB | ☀️ Rất rõ | Giọng trong, ít nhiễu |
    | 8-15 dB | 🌤️ Khá rõ | Có chút nhiễu |
    | < 8 dB | 🌫️ Không rõ | Nhiều nhiễu, breathy |
    
    #### 3. Spectral Contrast
    
    **Định nghĩa**: Độ tương phản giữa đỉnh và đáy của phổ
    
    **Ý nghĩa**: Contrast cao = formants rõ ràng = phát âm tốt
    
    | Contrast | Phân loại |
    |----------|-----------|
    | > 25 dB | Phát âm rõ |
    | 18-25 dB | Phát âm khá |
    | < 18 dB | Phát âm mờ |
    
    #### 4. Articulation Score (Điểm tổng hợp)
    
    **Công thức**:
    ```
    Score = Spectral Clarity (0-25)
          + HNR (0-25)
          + Spectral Contrast (0-25)
          + ZCR Variability (0-25)
    ```
    
    | Score | Phân loại |
    |-------|-----------|
    | 80-100 | ☀️ Rất rõ |
    | 60-80 | 🌤️ Khá rõ |
    | 40-60 | ☁️ Trung bình |
    | < 40 | 🌫️ Không rõ (mumbling) |
    """)

elif selected == "Attack Pattern (Mẫu tấn công)":
    st.header("⚡ Attack Pattern - Mẫu tấn công")
    
    st.markdown("""
    ### Attack Pattern là gì?
    
    **Attack Pattern** mô tả cách năng lượng âm thanh thay đổi từ đầu đến cuối một đoạn (chunk).
    
    ### Cách phân tích
    
    1. Chia chunk thành 10 segments
    2. Tính RMS của mỗi segment
    3. Tạo envelope (đường bao)
    4. Phân loại pattern
    
    ### Các loại Attack Pattern
    
    #### 1. 🟢 Strong → Weak (Tự nhiên)
    
    ```
    [████▓▓▒░░·]
    Đầu───────Cuối
    MẠNH → YẾU
    ```
    
    **Điều kiện**:
    - RMS đầu > 70% RMS giữa
    - RMS cuối < 70% RMS giữa
    
    **Ý nghĩa**: Âm thanh tự nhiên, không xử lý
    
    #### 2. 🔴 Soft → Strong (Dấu hiệu nén)
    
    ```
    [·░▒▓▓████]
    Đầu───────Cuối
    YẾU → MẠNH
    ```
    
    **Điều kiện**:
    - RMS đầu < 50% RMS giữa
    - RMS cuối > 80% RMS giữa
    
    **Ý nghĩa**: Có thể đã bị nén / xử lý
    
    #### 3. 🟡 Flat (Phẳng)
    
    ```
    [▓▓▓▓▓▓▓▓▓▓]
    Đầu───────Cuối
    ĐỀU ĐỀU
    ```
    
    **Điều kiện**: Envelope std < 0.15
    
    **Ý nghĩa**: Có thể đã nén hoặc giọng đều
    
    #### 4. ⚪ Variable (Biến thiên)
    
    **Điều kiện**: Không match các pattern trên
    
    **Ý nghĩa**: Pattern phức tạp, cần xem xét thêm
    
    ### Dấu hiệu NÉN ÂM
    
    Đếm các dấu hiệu sau:
    
    | Dấu hiệu | Điều kiện |
    |----------|-----------|
    | Đầu yếu | RMS start < 50% RMS mid |
    | Cuối mạnh | RMS end > 90% RMS mid |
    | Envelope phẳng | Std < 0.15 |
    | Pattern tăng dần | envelope[0] < [1] < [2] |
    | DR thấp | < 12 dB |
    
    - 3+ dấu hiệu → 🔴 **Nhiều khả năng bị nén**
    - 2 dấu hiệu → 🟡 **Có thể bị nén**
    - 0-1 dấu hiệu → 🟢 **Tự nhiên**
    """)

elif selected == "Emotion (Cảm xúc)":
    st.header("😀 Emotion - Ước tính cảm xúc")
    
    st.markdown("""
    ### Phương pháp ước tính
    
    Dựa trên kết hợp nhiều thông số:
    
    | Cảm xúc | Điều kiện | Ý nghĩa |
    |---------|-----------|---------|
    | 😊 Vui/Phấn khích | F0 > 160 Hz + Nhanh (>5/s) + To (RMS>0.06) | Pitch cao, nói nhanh, âm lượng lớn |
    | 😢 Buồn/Mệt | F0 < 130 Hz + Chậm (<3/s) + Nhỏ (RMS<0.04) | Pitch thấp, nói chậm, âm lượng nhỏ |
    | 😠 Giận/Căng thẳng | To (RMS>0.1) + F0 std > 50 Hz | Nói to, pitch biến thiên mạnh |
    | 😐 Đọc/Script | F0 std < 10 Hz + Chậm (<4/s) | Monotone, tốc độ đều |
    | 🙂 Trung tính | Không match | Bình thường |
    
    ### Naturalness Score (Điểm tự nhiên)
    
    **Thang điểm**: 0-100
    
    **Cách tính**:
    
    | Thành phần | Điều kiện tốt | Điểm |
    |------------|---------------|------|
    | Pitch variation | 15-40 Hz | +25 |
    | Dynamic range | > 18 dB | +25 |
    | Speed | 3-5.5 /s | +25 |
    | Harmonic ratio | > 60% | +25 |
    
    **Phân loại**:
    
    | Score | Phân loại |
    |-------|-----------|
    | 80-100 | 😊 Rất tự nhiên |
    | 60-80 | 🙂 Khá tự nhiên |
    | 40-60 | 🎭 Hơi giả tạo |
    | < 40 | 🤖 Không tự nhiên |
    
    ### Lưu ý
    
    ⚠️ **Emotion detection chỉ là ước tính**, không chính xác 100%. Các yếu tố ảnh hưởng:
    - Context (ngữ cảnh)
    - Văn hóa
    - Cá nhân
    - Chất lượng recording
    """)

elif selected == "Cách tính điểm":
    st.header("📊 Cách tính điểm Compression Score")
    
    st.markdown("""
    ### Hai chế độ tính điểm
    
    #### Mode 1: Target-based (Khuyến nghị)
    
    **Công thức**:
    ```
    Score = min(Số chunks nén / Số yêu cầu, 1) × 100%
    ```
    
    **Ví dụ** với Required = 2:
    
    | Compressed | Calculation | Score |
    |------------|-------------|-------|
    | 0 | 0/2 = 0 | 0% |
    | 1 | 1/2 = 0.5 | 50% |
    | 2 | 2/2 = 1 | 100% ✓ |
    | 3 | min(3/2, 1) = 1 | 100% ✓ |
    | 5 | min(5/2, 1) = 1 | 100% ✓ |
    
    **Ưu điểm**: Chỉ cần đạt số nén yêu cầu, không quan trọng tổng chunks
    
    #### Mode 2: Percentage
    
    **Công thức**:
    ```
    Score = (Số chunks nén / Tổng chunks) × 100%
    ```
    
    **Ví dụ** với 5 chunks:
    
    | Compressed | Calculation | Score |
    |------------|-------------|-------|
    | 1 | 1/5 | 20% |
    | 2 | 2/5 | 40% |
    | 3 | 3/5 | 60% |
    | 5 | 5/5 | 100% |
    
    **Ưu điểm**: Phản ánh tỉ lệ nén thực tế
    
    ### Cách chọn mode
    
    | Tình huống | Mode phù hợp |
    |------------|--------------|
    | Yêu cầu cố định số lần nén | Target-based |
    | Muốn biết tỉ lệ nén | Percentage |
    | File ngắn, ít chunks | Target-based |
    | File dài, nhiều chunks | Percentage |
    
    ### Ví dụ thực tế
    
    **Scenario**: Yêu cầu đọc 2 lần nén âm
    
    - File A: 3 chunks, 2 nén → Target: 100%, Percentage: 67%
    - File B: 10 chunks, 2 nén → Target: 100%, Percentage: 20%
    - File C: 5 chunks, 1 nén → Target: 50%, Percentage: 20%
    
    → Dùng **Target-based** để đánh giá đạt/không đạt yêu cầu
    """)
    
    st.success("""
    💡 **Mẹo**: 
    - Vào **Settings** để thay đổi:
      - Số nén yêu cầu (Required)
      - Chế độ tính điểm (Mode)
      - Ngưỡng phát hiện nén (DR threshold)
    """)

# Footer
st.markdown("---")
st.caption("📖 Tài liệu Audio Analyzer v2.0 | Cập nhật: 2024")
