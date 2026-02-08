import streamlit as st
import yt_dlp
import os
import uuid
from datetime import datetime

# Page config - must be first Streamlit command
st.set_page_config(
    page_title="Instagram Reel Downloader",
    page_icon="📥",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Valid credentials
VALID_USERNAME = "raja@1234"
VALID_PASSWORD = "9988"

# Custom CSS for polished UI
st.markdown("""
<style>
    /* Main theme - clean dark gradient */
    .stApp {
        background: linear-gradient(135deg, #0f0f23 0%, #1a1a2e 50%, #16213e 100%);
    }
    
    /* Login card styling */
    .login-card {
        background: linear-gradient(145deg, rgba(255,255,255,0.08) 0%, rgba(255,255,255,0.02) 100%);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255,255,255,0.1);
        border-radius: 20px;
        padding: 3rem;
        margin: 2rem auto;
        max-width: 420px;
        box-shadow: 0 25px 50px rgba(0,0,0,0.3);
    }
    
    .login-title {
        font-size: 2rem;
        font-weight: 700;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 0.5rem;
    }
    
    .login-subtitle {
        color: rgba(255,255,255,0.6);
        text-align: center;
        margin-bottom: 2rem;
    }
    
    /* Dashboard header */
    .dashboard-header {
        background: linear-gradient(90deg, rgba(102, 126, 234, 0.2) 0%, rgba(118, 75, 162, 0.2) 100%);
        border: 1px solid rgba(255,255,255,0.1);
        border-radius: 16px;
        padding: 1.5rem 2rem;
        margin-bottom: 2rem;
    }
    
    .dashboard-title {
        font-size: 1.8rem;
        font-weight: 700;
        color: white;
        margin: 0;
    }
    
    /* Stats cards */
    .stat-card {
        background: linear-gradient(145deg, rgba(255,255,255,0.08) 0%, rgba(255,255,255,0.02) 100%);
        border: 1px solid rgba(255,255,255,0.1);
        border-radius: 16px;
        padding: 1.5rem;
        text-align: center;
        transition: transform 0.2s;
    }
    
    .stat-card:hover {
        transform: translateY(-2px);
    }
    
    .stat-value {
        font-size: 2rem;
        font-weight: 700;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    
    .stat-label {
        color: rgba(255,255,255,0.6);
        font-size: 0.9rem;
    }
    
    /* Download section */
    .download-section {
        background: linear-gradient(145deg, rgba(255,255,255,0.06) 0%, rgba(255,255,255,0.02) 100%);
        border: 1px solid rgba(255,255,255,0.08);
        border-radius: 20px;
        padding: 2rem;
        margin: 2rem 0;
    }
    
    /* Button styling */
    .stButton > button {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%) !important;
        color: white !important;
        border: none !important;
        border-radius: 12px !important;
        padding: 0.6rem 1.5rem !important;
        font-weight: 600 !important;
        transition: all 0.3s !important;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(102, 126, 234, 0.4);
    }
    
    /* Input styling */
    .stTextInput > div > div > input {
        background: rgba(255,255,255,0.05) !important;
        border: 1px solid rgba(255,255,255,0.1) !important;
        border-radius: 12px !important;
        color: white !important;
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
</style>
""", unsafe_allow_html=True)


def download_video(url, output_path):
    """Download Instagram reel using yt-dlp"""
    ydl_opts = {
        'format': 'mp4',
        'outtmpl': output_path,
        'quiet': True,
        'no_warnings': True,
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])


def login_page():
    """Render the login page"""
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown('<div class="login-card">', unsafe_allow_html=True)
        st.markdown('<p class="login-title">📥 Instagram Reel Downloader</p>', unsafe_allow_html=True)
        st.markdown('<p class="login-subtitle">Sign in to access your dashboard</p>', unsafe_allow_html=True)
        
        with st.form("login_form"):
            username = st.text_input("Username", placeholder="Enter your username", key="login_user")
            password = st.text_input("Password", type="password", placeholder="Enter your password", key="login_pass")
            submitted = st.form_submit_button("Sign In")
            
            if submitted:
                if username == VALID_USERNAME and password == VALID_PASSWORD:
                    st.session_state["authenticated"] = True
                    st.session_state["username"] = username
                    st.rerun()
                else:
                    st.error("Invalid username or password. Please try again.")
        
        st.markdown('</div>', unsafe_allow_html=True)


def dashboard():
    """Render the main dashboard"""
    # Initialize session state for download history
    if "download_history" not in st.session_state:
        st.session_state["download_history"] = []
    
    # Header
    col1, col2 = st.columns([3, 1])
    with col1:
        st.markdown('<div class="dashboard-header"><h1 class="dashboard-title">📥 Instagram Reel Downloader Dashboard</h1></div>', unsafe_allow_html=True)
    with col2:
        st.markdown(f"**Welcome, {st.session_state.get('username', 'User')}**")
        if st.button("Logout"):
            st.session_state["authenticated"] = False
            st.rerun()
    
    # Stats row
    total_downloads = len(st.session_state["download_history"])
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown(f'''
        <div class="stat-card">
            <div class="stat-value">{total_downloads}</div>
            <div class="stat-label">Total Downloads</div>
        </div>
        ''', unsafe_allow_html=True)
    with col2:
        st.markdown(f'''
        <div class="stat-card">
            <div class="stat-value">📱</div>
            <div class="stat-label">Reels Ready</div>
        </div>
        ''', unsafe_allow_html=True)
    with col3:
        st.markdown(f'''
        <div class="stat-card">
            <div class="stat-value">⚡</div>
            <div class="stat-label">Fast & Easy</div>
        </div>
        ''', unsafe_allow_html=True)
    with col4:
        st.markdown(f'''
        <div class="stat-card">
            <div class="stat-value">🎬</div>
            <div class="stat-label">MP4 Format</div>
        </div>
        ''', unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Main download section
    st.markdown("### 🎯 Download a Reel")
    
    with st.container():
        url = st.text_input(
            "Paste Instagram Reel URL",
            placeholder="https://www.instagram.com/reel/...",
            key="reel_url"
        )
        
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            if st.button("Download Reel", use_container_width=True):
                if url:
                    unique_id = str(uuid.uuid4())
                    output_path = f"downloaded_video_{unique_id}.mp4"
                    try:
                        with st.spinner("Downloading and converting video..."):
                            download_video(url, output_path)
                        
                        st.session_state["download_history"].append({
                            "url": url,
                            "filename": f"video_{unique_id}.mp4",
                            "path": output_path,
                            "date": datetime.now().strftime("%Y-%m-%d %H:%M")
                        })
                        
                        st.success("✅ Download completed! Click below to save.")
                        with open(output_path, "rb") as f:
                            st.download_button(
                                label="📥 Download MP4",
                                data=f,
                                file_name=f"video_{unique_id}.mp4",
                                mime="video/mp4",
                                use_container_width=True
                            )
                    except Exception as e:
                        st.error(f"Error: {str(e)}")
                        st.info("Make sure the URL is a valid Instagram reel. Some reels may be private or restricted.")
                else:
                    st.warning("Please enter an Instagram reel URL first.")
    
    st.markdown("---")
    
    # Download history
    if st.session_state["download_history"]:
        st.markdown("### 📋 Recent Downloads")
        for i, item in enumerate(reversed(st.session_state["download_history"][-5:])):
            with st.expander(f"Reel - {item['date']}"):
                st.caption(item["url"])
                if os.path.exists(item["path"]):
                    with open(item["path"], "rb") as f:
                        st.download_button(
                            f"Download {item['filename']}",
                            data=f,
                            file_name=item["filename"],
                            mime="video/mp4",
                            key=f"hist_{i}_{item['filename']}"
                        )


def main():
    """Main app entry point"""
    if "authenticated" not in st.session_state:
        st.session_state["authenticated"] = False
    
    if st.session_state["authenticated"]:
        dashboard()
    else:
        login_page()


if __name__ == "__main__":
    main()
