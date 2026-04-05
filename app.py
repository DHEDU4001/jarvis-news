import streamlit as st
from news_scraper import get_indian_news
from news_fetcher import fetch_api_news
from ai_summarizer import generate_summary

# --- Page Config ---
st.set_page_config(layout="wide", page_icon="⚡", page_title="J.A.R.V.I.S. News Center", initial_sidebar_state="collapsed")

# --- Advanced CSS Styling & Mobile Responsiveness ---
st.markdown("""
    <style>
    /* Force dark theme colors */
    .stApp {
        background-color: #0e1117;
        color: #fafafa;
    }

    /* --- TAB VISIBILITY FIX --- */
    .stTabs [data-baseweb="tab-list"] {
        background-color: transparent;
    }
    .stTabs [data-baseweb="tab"] {
        color: #8b9bb4 !important; /* Bright silver for unselected tabs */
        font-weight: 600;
    }
    .stTabs [aria-selected="true"] {
        color: #00f2fe !important; /* Cyan for selected tab */
        border-bottom-color: #00f2fe !important;
    }

    /* Top Header */
    .main-header {
        font-size: 3.5rem;
        font-weight: 900;
        background: -webkit-linear-gradient(45deg, #00f2fe, #4facfe);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        letter-spacing: 2px;
    }

    /* Scrolling News Ticker */
    .news-ticker {
        background: #161b22;
        color: #00f2fe;
        padding: 12px;
        font-weight: bold;
        border-radius: 8px;
        margin-top: 10px;
        margin-bottom: 30px;
        border-left: 4px solid #00f2fe;
    }

    /* Desktop Card Layout */
    .news-card {
        background: rgba(30, 34, 45, 0.6);
        border-radius: 16px;
        padding: 0;
        margin-bottom: 30px;
        border: 1px solid rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(10px);
        transition: all 0.3s ease;
        height: 620px; 
        display: flex;
        flex-direction: column;
        overflow: hidden;
    }

    .news-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 10px 30px rgba(0, 242, 254, 0.15);
        border: 1px solid rgba(0, 242, 254, 0.4);
    }

    .img-container {
        position: relative;
        height: 220px;
        width: 100%;
    }
    .news-img {
        width: 100%;
        height: 100%;
        object-fit: cover;
    }
    .img-overlay {
        position: absolute;
        bottom: 0;
        left: 0;
        width: 100%;
        height: 60%;
        background: linear-gradient(to top, rgba(30, 34, 45, 1), transparent);
    }

    .news-content {
        padding: 20px;
        display: flex;
        flex-direction: column;
        flex-grow: 1;
    }

    .source-badge {
        display: inline-block;
        background: rgba(0, 242, 254, 0.1);
        color: #00f2fe;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 0.75rem;
        font-weight: 800;
        margin-bottom: 12px;
        align-self: flex-start;
    }

    .news-title {
        font-size: 1.15rem;
        font-weight: 700;
        line-height: 1.4;
        margin-bottom: 15px;
        color: #ffffff;
        display: -webkit-box;
        -webkit-line-clamp: 3;
        -webkit-box-orient: vertical;
        overflow: hidden;
    }

    .summary-list {
        list-style-type: none;
        padding-left: 0;
        margin-bottom: auto; 
    }
    .summary-list li {
        position: relative;
        padding-left: 24px;
        margin-bottom: 10px;
        font-size: 0.9rem;
        color: #a0aec0;
    }
    .summary-list li::before {
        content: "⚡";
        position: absolute;
        left: 0;
        font-size: 0.8rem;
        color: #00f2fe;
    }

    .btn-read {
        background: rgba(0, 242, 254, 0.05);
        color: #00f2fe !important;
        padding: 15px 0;
        border-top: 1px solid rgba(255, 255, 255, 0.05);
        text-decoration: none;
        font-weight: 800;
        text-align: center;
        display: block;
        margin-top: 15px;
        font-size: 0.85rem;
    }

    /* --- MOBILE RESPONSIVENESS RULES --- */
    @media (max-width: 768px) {
        .main-header {
            font-size: 2.2rem; /* Shrink header for phones */
        }
        .news-card {
            height: auto; /* Let cards stretch naturally on phones */
            min-height: 500px;
        }
        .st-emotion-cache-11r40zm {
            /* Forces columns to stack natively on mobile devices */
            flex-direction: column;
        }
    }
    </style>
""", unsafe_allow_html=True)

# --- Header Area ---
st.markdown("<h1 class='main-header'>J.A.R.V.I.S. INTELLIGENCE</h1>", unsafe_allow_html=True)
# --- Manual Refresh Button ---
col1, col2, col3 = st.columns([1, 2, 1]) # Centers the button
with col2:
    if st.button("🔄 FORCE REFRESH INTEL", use_container_width=True):
        st.cache_data.clear() # Wipes the memory
        st.rerun() # Instantly reloads the page to fetch new data

# --- Data Fetching ---
@st.cache_data(ttl=3600)
def get_processed_news():
    india = get_indian_news(limit=6)
    us = fetch_api_news('us', limit=6)
    global_news = fetch_api_news('global', limit=6)
    return {"india": india, "us": us, "global": global_news}

with st.spinner("Analyzing global data streams..."):
    news_data = get_processed_news()

# --- Scrolling Ticker Tape ---
if news_data["india"]:
    latest_headline = news_data["india"][0].get("title", "Fetching latest headlines...")
    st.markdown(f"""
        <div class='news-ticker'>
            <marquee behavior="scroll" direction="left" scrollamount="8">
                🔴 LATEST INTEL: {latest_headline} &nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp; AI Summaries generated by Llama 3.1
            </marquee>
        </div>
    """, unsafe_allow_html=True)

# --- Card Rendering Logic ---
def render_news_grid(articles):
    if not articles:
        st.warning("No intel found for this sector.")
        return

    # Streamlit automatically handles column stacking on mobile screens
    cols = st.columns(3)
    for i, article in enumerate(articles):
        with cols[i % 3]:
            img = article.get('image_url', 'https://via.placeholder.com/420x250/161b22/00f2fe?text=NO+IMAGE')
            title = article.get('title', 'Headline Unavailable')
            source = article.get('source', 'Web')
            flag = article.get('flag', '🌐')
            url = article.get('url', '#')
            
            summary = generate_summary(title)
            bullets_html = "".join([f"<li>{bullet}</li>" for bullet in summary])
            
            st.markdown(f"""
                <div class='news-card'>
                    <div class='img-container'>
                        <img src='{img}' class='news-img'>
                        <div class='img-overlay'></div>
                    </div>
                    <div class='news-content'>
                        <div class='source-badge'>{flag} {source}</div>
                        <div class='news-title'>{title}</div>
                        <ul class='summary-list'>
                            {bullets_html}
                        </ul>
                        <a href='{url}' target='_blank' class='btn-read'>ACCESS FULL REPORT ➔</a>
                    </div>
                </div>
            """, unsafe_allow_html=True)

# --- Navigation Tabs ---
tab1, tab2, tab3 = st.tabs(["🇮🇳 INDIA STRATEGIC", "🇺🇸 US INTEL", "🌍 GLOBAL FEED"])

with tab1:
    render_news_grid(news_data["india"])
with tab2:
    render_news_grid(news_data["us"])
with tab3:
    render_news_grid(news_data["global"])
