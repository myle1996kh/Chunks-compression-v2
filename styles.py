"""
SHARED STYLES - Minimalism & Swiss Design
Clean, simple, spacious, high contrast
"""

import textwrap

SWISS_CSS = """
<style>
    /* ===== MINIMALIST SWISS DESIGN ===== */
    /* ===== MINIMALIST SWISS DESIGN - WHITE, BLACK & RED ===== */
    
    /* === ROOT VARIABLES === */
    :root {
        --bg-primary: #FFFFFF;
        --bg-secondary: #FFFFFF;
        --bg-dark: #000000;
        --bg-card: #FFFFFF;
        --text-primary: #000000;
        --text-secondary: #000000;
        --text-muted: #444444;
        --accent-red: #FF0000;
        --accent-red-light: #FFEEEE;
        --border-light: #000000;
        --border-dark: #000000;
        --success: #000000; /* Minimalist success */
        --warning: #000000; /* Minimalist warning */
        --shadow-sm: none;
        --shadow-md: 4px 4px 0px #000000;
        --shadow-lg: 8px 8px 0px #000000;
        --radius-sm: 0px;
        --radius-md: 0px;
        --radius-lg: 0px;
        --font-mono: 'SF Mono', 'Monaco', 'Inconsolata', monospace;
    }
    
    /* === DARK MODE OVERRIDES === */
    @media (prefers-color-scheme: dark) {
        :root {
            --bg-primary: #000000;
            --bg-secondary: #000000;
            --bg-card: #000000;
            --text-primary: #FFFFFF;
            --text-secondary: #FFFFFF;
            --text-muted: #BBBBBB;
            --border-light: #FFFFFF;
            --border-dark: #FFFFFF;
            --shadow-md: 4px 4px 0px #FFFFFF;
            --shadow-lg: 8px 8px 0px #FFFFFF;
        }
    }
    
    /* Force dark mode for Streamlit if needed, but let's respect system pref or force specific look */
    /* The user asked for White, Black & Red. Usually this means high contrast. */
    
    .stApp {
        background-color: var(--bg-primary) !important;
        color: var(--text-primary) !important;
    }
    
    /* === TYPOGRAPHY === */
    h1, h2, h3, h4, h5, h6 {
        font-weight: 800 !important;
        letter-spacing: -0.03em !important;
        color: var(--text-primary) !important;
        text-transform: uppercase !important;
    }
    
    h1 { font-size: 3.5rem !important; line-height: 0.9 !important; }
    h2 { font-size: 2.5rem !important; }
    h3 { font-size: 1.5rem !important; }
    
    p, div, span, label {
        color: var(--text-primary) !important;
    }
    
    /* === SIDEBAR === */
    [data-testid="stSidebar"] {
        background: var(--bg-primary) !important;
        border-right: 2px solid var(--border-light) !important;
    }
    
    [data-testid="stSidebar"] [data-testid="stMarkdown"] {
        color: var(--text-primary) !important;
    }
    
    /* Sidebar navigation items */
    [data-testid="stSidebarNav"] {
        padding-top: 0 !important;
    }
    
    [data-testid="stSidebarNav"] a {
        color: var(--text-primary) !important;
        font-weight: 700 !important;
        padding: 12px 16px !important;
        border-radius: 0px !important;
        margin: 2px 8px !important;
        border: 1px solid transparent !important;
        transition: all 0.1s ease !important;
        text-transform: uppercase !important;
    }
    
    [data-testid="stSidebarNav"] a:hover {
        background: var(--bg-primary) !important;
        border: 1px solid var(--border-light) !important;
        color: var(--accent-red) !important;
    }
    
    [data-testid="stSidebarNav"] a[aria-current="page"] {
        background: var(--accent-red) !important;
        color: #FFFFFF !important;
        border: 1px solid var(--accent-red) !important;
    }
    
    /* Sidebar headers */
    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3 {
        color: var(--accent-red) !important;
        font-size: 1rem !important;
        text-transform: uppercase !important;
        letter-spacing: 0.1em !important;
        margin-top: 24px !important;
        margin-bottom: 8px !important;
        padding-left: 0 !important;
        opacity: 1;
        border-bottom: 2px solid var(--accent-red) !important;
        display: inline-block !important;
    }
    
    /* Sidebar inputs */
    [data-testid="stSidebar"] .stSlider label,
    [data-testid="stSidebar"] .stNumberInput label,
    [data-testid="stSidebar"] .stRadio label,
    [data-testid="stSidebar"] .stSelectbox label {
        color: var(--text-primary) !important;
        font-size: 0.85rem !important;
        font-weight: 700 !important;
        text-transform: uppercase !important;
    }
    
    [data-testid="stSidebar"] input,
    [data-testid="stSidebar"] select {
        background: var(--bg-primary) !important;
        border: 2px solid var(--border-light) !important;
        color: var(--text-primary) !important;
        border-radius: 0px !important;
    }
    
    /* === MAIN CONTENT === */
    .main .block-container {
        padding-top: 2rem !important;
        max-width: 1200px !important;
    }
    
    /* === TABS === */
    .stTabs [data-baseweb="tab-list"] {
        background: transparent !important;
        gap: 0 !important;
        border-bottom: 2px solid var(--border-light) !important;
        padding: 0 !important;
    }
    
    .stTabs [data-baseweb="tab"] {
        background: transparent !important;
        border: none !important;
        border-right: 1px solid var(--border-light) !important;
        border-radius: 0 !important;
        color: var(--text-primary) !important;
        font-weight: 700 !important;
        padding: 12px 24px !important;
        margin: 0 !important;
        text-transform: uppercase !important;
    }
    
    .stTabs [data-baseweb="tab"]:hover {
        color: var(--accent-red) !important;
    }
    
    .stTabs [aria-selected="true"] {
        background: var(--accent-red) !important;
        color: #FFFFFF !important;
        border-bottom: none !important;
    }
    
    /* === BUTTONS === */
    .stButton > button {
        background: var(--bg-primary) !important;
        color: var(--text-primary) !important;
        border: 2px solid var(--border-light) !important;
        border-radius: 0px !important;
        font-weight: 800 !important;
        padding: 10px 24px !important;
        text-transform: uppercase !important;
        box-shadow: 4px 4px 0px var(--border-light) !important;
        transition: all 0.1s ease !important;
    }
    
    .stButton > button:hover {
        transform: translate(2px, 2px) !important;
        box-shadow: 2px 2px 0px var(--border-light) !important;
        color: var(--accent-red) !important;
        border-color: var(--accent-red) !important;
    }
    
    .stButton > button:active {
        transform: translate(4px, 4px) !important;
        box-shadow: none !important;
    }
    
    /* Secondary button */
    .stButton > button[kind="secondary"] {
        background: transparent !important;
        border: 2px solid var(--border-light) !important;
        color: var(--text-primary) !important;
    }
    
    /* === FILE UPLOADER === */
    [data-testid="stFileUploader"] {
        border: 2px dashed var(--border-light) !important;
        border-radius: 0px !important;
        padding: 24px !important;
        background: var(--bg-primary) !important;
        transition: all 0.2s ease !important;
    }
    
    [data-testid="stFileUploader"]:hover {
        border-color: var(--accent-red) !important;
        background: var(--bg-primary) !important;
    }
    
    /* === METRICS === */
    [data-testid="stMetricValue"] {
        font-size: 2.5rem !important;
        font-weight: 900 !important;
        color: var(--text-primary) !important;
    }
    
    [data-testid="stMetricLabel"] {
        color: var(--text-primary) !important;
        font-size: 0.85rem !important;
        text-transform: uppercase !important;
        font-weight: 700 !important;
        letter-spacing: 0.05em !important;
    }
    
    /* === DATAFRAME === */
    .stDataFrame {
        border: 2px solid var(--border-light) !important;
        border-radius: 0px !important;
    }
    
    /* === EXPANDER === */
    .streamlit-expanderHeader {
        background: var(--bg-primary) !important;
        border: 2px solid var(--border-light) !important;
        border-radius: 0px !important;
        font-weight: 700 !important;
        color: var(--text-primary) !important;
    }
    
    .streamlit-expanderContent {
        border: 2px solid var(--border-light) !important;
        border-top: none !important;
    }
    
    /* === DIVIDER === */
    hr {
        border-color: var(--border-light) !important;
        border-width: 2px !important;
        margin: 32px 0 !important;
        opacity: 1 !important;
    }
    
    /* === INFO/WARNING/ERROR BOXES === */
    .stAlert {
        border-radius: 0px !important;
        border: 2px solid var(--border-light) !important;
        background-color: var(--bg-primary) !important;
        color: var(--text-primary) !important;
    }
    
    /* === SELECTBOX === */
    .stSelectbox > div > div {
        background: var(--bg-primary) !important;
        border: 2px solid var(--border-light) !important;
        border-radius: 0px !important;
        color: var(--text-primary) !important;
    }
    
    /* === NUMBER INPUT === */
    .stNumberInput > div > div > input {
        background: var(--bg-primary) !important;
        border: 2px solid var(--border-light) !important;
        border-radius: 0px !important;
        color: var(--text-primary) !important;
    }
    
    /* === SLIDER === */
    .stSlider > div > div > div > div {
        background: var(--accent-red) !important;
    }
    
    /* === RADIO === */
    .stRadio > div {
        gap: 16px !important;
    }
    
    .stRadio label {
        color: var(--text-primary) !important;
        font-weight: 600 !important;
    }
    
    /* === CHECKBOX === */
    .stCheckbox label {
        color: var(--text-primary) !important;
        font-weight: 600 !important;
    }
    /* === AUDIO PLAYER === */
    audio {
        border-radius: 8px !important;
    }
</style>
"""

# Component styles with inline CSS (for components that don't work with class-based CSS)

def get_header_html(logo_b64: str = None) -> str:
    """Get header HTML with logo"""
    if logo_b64:
        return f"""<div style="text-align: center; padding: 24px 0; margin-bottom: 32px;">
<img src="data:image/png;base64,{logo_b64}" alt="CHUNKS" style="max-width: 160px; height: auto;">
<p style="color: #000000; font-size: 0.9rem; letter-spacing: 0.2em; text-transform: uppercase; margin-top: 12px; font-weight: 700;">Audio Compression Analyzer</p>
</div>"""
    else:
        return """<div style="text-align: center; padding: 24px 0; margin-bottom: 32px;">
<h1 style="color: #FF0000; font-size: 3.5rem; font-weight: 900; margin: 0; line-height: 0.9; text-transform: uppercase;">CHUNKS</h1>
<p style="color: #000000; font-size: 0.9rem; letter-spacing: 0.2em; text-transform: uppercase; margin-top: 12px; font-weight: 700;">Audio Compression Analyzer</p>
</div>"""


def get_score_card_html(score: float, hard: int, light: int, required: int, 
                        total: int, light_weight: int) -> str:
    """Get score card HTML"""
    
    # Color based on score - Always use red for the percentage to emphasize
    score_color = "#FF0000"
    
    # Progress bar color based on score
    if score >= 100:
        bar_color = "#FF0000"
    elif score >= 50:
        bar_color = "#FF0000"
    else:
        bar_color = "#FF0000"
    
    effective = hard + (light * light_weight / 100)
    
    return f"""<div style="background: #000000; border: 4px solid #FFFFFF; border-radius: 0px; padding: 32px; margin: 24px 0; box-shadow: 8px 8px 0px #FFFFFF; display: flex; flex-direction: column; align-items: flex-start;">
<p style="color: #FFFFFF; font-size: 0.85rem; text-transform: uppercase; letter-spacing: 0.1em; margin-bottom: 8px; font-weight: 800; border-bottom: 2px solid #FFFFFF; padding-bottom: 4px;">Compression Score</p>
<div style="display: flex; align-items: baseline; gap: 16px; margin-bottom: 16px;">
<p style="color: {score_color}; font-size: 6rem; font-weight: 900; line-height: 0.9; margin: 0; letter-spacing: -0.05em;">{score:.0f}%</p>
</div>
<div style="background: #333333; border: 2px solid #FFFFFF; border-radius: 0px; height: 16px; width: 100%; margin-bottom: 24px; overflow: hidden;">
<div style="background: {bar_color}; height: 100%; width: {min(score, 100)}%; border-radius: 0px; transition: width 0.5s ease;"></div>
</div>
<div style="display: grid; grid-template-columns: repeat(5, 1fr); gap: 16px; width: 100%; border-top: 2px solid #FFFFFF; padding-top: 16px;">
<div><p style="font-size: 0.7rem; text-transform: uppercase; color: #999; font-weight: 700; margin: 0;">Hard</p><p style="font-size: 1.5rem; font-weight: 800; color: #FFFFFF; margin: 0;">{hard}</p></div>
<div><p style="font-size: 0.7rem; text-transform: uppercase; color: #999; font-weight: 700; margin: 0;">Light</p><p style="font-size: 1.5rem; font-weight: 800; color: #FFFFFF; margin: 0;">{light}</p></div>
<div><p style="font-size: 0.7rem; text-transform: uppercase; color: #999; font-weight: 700; margin: 0;">Effective</p><p style="font-size: 1.5rem; font-weight: 800; color: #FFFFFF; margin: 0;">{effective:.1f}</p></div>
<div style="border-left: 2px solid #FFFFFF; padding-left: 16px;"><p style="font-size: 0.7rem; text-transform: uppercase; color: #999; font-weight: 700; margin: 0;">Required</p><p style="font-size: 1.5rem; font-weight: 800; color: #FFFFFF; margin: 0;">{required}</p></div>

</div>
</div>"""


def get_stats_grid_html(num_chunks: int, hard: int, light: int, 
                        natural: int, pauses: int, duration: float) -> str:
    """Get stats grid HTML"""
    
    compressed = hard + light
    
    return f"""<div style="display: grid; grid-template-columns: repeat(6, 1fr); gap: 12px; margin: 24px 0;">
<div style="background: #000000; border: 2px solid #FFFFFF; border-radius: 0px; padding: 20px 16px; text-align: center; box-shadow: 4px 4px 0px #FFFFFF;">
<p style="color: #FF0000; font-size: 1.75rem; font-weight: 800; margin: 0;">{compressed}/{num_chunks}</p>
<p style="color: #FF0000; font-size: 0.75rem; text-transform: uppercase; letter-spacing: 0.1em; margin: 8px 0 0 0; font-weight: 700;">Total Compressed</p>
</div>
<div style="background: #000000; border: 2px solid #FFFFFF; border-radius: 0px; padding: 20px 16px; text-align: center; box-shadow: 4px 4px 0px #FFFFFF;">
<p style="color: #FF0000; font-size: 1.75rem; font-weight: 800; margin: 0;">{hard}</p>
<p style="color: #FF0000; font-size: 0.75rem; text-transform: uppercase; letter-spacing: 0.1em; margin: 8px 0 0 0; font-weight: 700;">Compressed</p>
</div>
<div style="background: #000000; border: 2px solid #FFFFFF; border-radius: 0px; padding: 20px 16px; text-align: center; box-shadow: 4px 4px 0px #FFFFFF;">
<p style="color: #FFFFFF; font-size: 1.75rem; font-weight: 800; margin: 0;">{light}</p>
<p style="color: #FFFFFF; font-size: 0.75rem; text-transform: uppercase; letter-spacing: 0.1em; margin: 8px 0 0 0; font-weight: 700;">Light Compressed</p>
</div>
<div style="background: #000000; border: 2px solid #FFFFFF; border-radius: 0px; padding: 20px 16px; text-align: center; box-shadow: 4px 4px 0px #FFFFFF;">
<p style="color: #FFFFFF; font-size: 1.75rem; font-weight: 800; margin: 0;">{natural}</p>
<p style="color: #FFFFFF; font-size: 0.75rem; text-transform: uppercase; letter-spacing: 0.1em; margin: 8px 0 0 0; font-weight: 700;">Natural</p>
</div>
<div style="background: #000000; border: 2px solid #FFFFFF; border-radius: 0px; padding: 20px 16px; text-align: center; box-shadow: 4px 4px 0px #FFFFFF;">
<p style="color: #FFFFFF; font-size: 1.75rem; font-weight: 800; margin: 0;">{pauses}</p>
<p style="color: #FFFFFF; font-size: 0.75rem; text-transform: uppercase; letter-spacing: 0.1em; margin: 8px 0 0 0; font-weight: 700;">Pauses</p>
</div>
<div style="background: #000000; border: 2px solid #FFFFFF; border-radius: 0px; padding: 20px 16px; text-align: center; box-shadow: 4px 4px 0px #FFFFFF;">
<p style="color: #FFFFFF; font-size: 1.75rem; font-weight: 800; margin: 0;">{duration:.1f}s</p>
<p style="color: #FFFFFF; font-size: 0.75rem; text-transform: uppercase; letter-spacing: 0.1em; margin: 8px 0 0 0; font-weight: 700;">Duration</p>
</div>
</div>"""


def get_signs_block_html(signs: dict) -> str:
    """Get compression signs block HTML"""
    
    sign_definitions = [
        ('weak_start', '📉', 'Weak Start'),
        ('strong_end', '📈', 'Strong End'),
        ('flat_envelope', '➖', 'Flat Envelope'),
        ('increasing_pattern', '📊', 'Increasing'),
        ('low_dr', '🎚️', 'Low DR'),
    ]
    
    html = """<div style="background: #000000; border: 2px solid #FFFFFF; border-radius: 0px; padding: 20px; margin: 24px 0; box-shadow: 4px 4px 0px #FFFFFF;">
<p style="color: #FFFFFF; font-size: 0.75rem; text-transform: uppercase; letter-spacing: 0.1em; margin: 0 0 16px 0; font-weight: 700;">Compression Signs</p>
<div style="display: flex; gap: 12px; flex-wrap: wrap;">"""
    
    for key, icon, name in sign_definitions:
        count = signs.get(key, 0)
        is_active = count > 0
        
        if is_active:
            bg_color = "#000000"
            border_color = "#FF0000"
            text_color = "#FFFFFF"
            count_color = "#FF0000"
        else:
            bg_color = "#000000"
            border_color = "#666666"
            text_color = "#999999"
            count_color = "#666666"
        
        html += f"""<div style="background: {bg_color}; border: 2px solid {border_color}; border-radius: 0px; padding: 12px 16px; display: flex; align-items: center; gap: 12px; flex: 1; min-width: 140px;">
<span style="font-size: 1.25rem;">{icon}</span>
<div>
<p style="color: {text_color}; font-size: 0.85rem; font-weight: 700; margin: 0;">{name}</p>
<p style="color: {count_color}; font-size: 0.75rem; margin: 4px 0 0 0; font-weight: 600;">{count} chunks</p>
</div>
</div>"""
    
    html += "</div></div>"
    return html


def get_chunks_grid_html(chunks: list) -> str:
    """Get chunks grid HTML"""
    
    if not chunks:
        return "<p style='color: #999999; text-align: center;'>No chunks detected</p>"
    
    # Legend
    html = """<div style="display: flex; gap: 24px; justify-content: center; margin-bottom: 16px;">
<div style="display: flex; align-items: center; gap: 8px;">
<div style="width: 12px; height: 12px; background: #FF0000; border-radius: 0px;"></div>
<span style="color: #FFFFFF; font-size: 0.8rem; font-weight: 700;">Hard</span>
</div>
<div style="display: flex; align-items: center; gap: 8px;">
<div style="width: 12px; height: 12px; background: #FFFFFF; border: 2px solid #FFFFFF; border-radius: 0px;"></div>
<span style="color: #FFFFFF; font-size: 0.8rem; font-weight: 700;">Light</span>
</div>
<div style="display: flex; align-items: center; gap: 8px;">
<div style="width: 12px; height: 12px; border: 2px solid #FFFFFF; background: transparent; border-radius: 0px;"></div>
<span style="color: #FFFFFF; font-size: 0.8rem; font-weight: 700;">Natural</span>
</div>
</div>
<div style="display: flex; flex-wrap: wrap; gap: 8px; justify-content: center; padding: 20px; background: #000000; border: 2px solid #FFFFFF; border-radius: 0px; box-shadow: 4px 4px 0px #FFFFFF;">"""
    
    for chunk in chunks:
        level = chunk['compression_level']
        
        if level == 'hard':
            bg = "#FF0000"
            color = "#FFFFFF"
        elif level == 'light':
            bg = "#000000"
            color = "#FFFFFF"
        else:
            bg = "#000000"
            color = "#FFFFFF"
        
        border_style = f"border: 2px solid #FFFFFF;" if level == 'natural' else "border: none;"
        
        html += f"""<div style="width: 56px; height: 72px; background: {bg}; {border_style} border-radius: 0px; display: flex; flex-direction: column; align-items: center; justify-content: center; color: {color};">
<span style="font-size: 0.9rem; opacity: 1; font-weight: 700;">#{chunk['index']}</span>
<span style="font-size: 0.65rem; opacity: 0.8;">{chunk['duration']:.2f}s</span>
</div>"""
    
    html += "</div>"
    return html


def get_section_title_html(text: str) -> str:
    """Get section title HTML"""
    return f"""<h3 style="color: #FFFFFF; font-size: 1.25rem; font-weight: 800; margin: 32px 0 16px 0; padding-left: 12px; border-left: 6px solid #FF0000; text-transform: uppercase;">{text}</h3>"""