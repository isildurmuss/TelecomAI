"""
TelekomAI Frontend - Streamlit Ana Uygulama
AI destekli telekomünikasyon altyapı erişilebilirlik analiz sistemi
"""
import streamlit as st
import requests
import os

# Sayfa ayarları
st.set_page_config(
    page_title="TelekomAI - Altyapi Analiz",
    page_icon="📡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Backend URL
BACKEND_URL = os.getenv("BACKEND_URL", "http://localhost:8000")

# Custom CSS
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

    .stApp {
        font-family: 'Inter', sans-serif;
    }

    .main-header {
        background: linear-gradient(135deg, #0f0c29, #302b63, #24243e);
        padding: 2rem;
        border-radius: 16px;
        margin-bottom: 2rem;
        text-align: center;
        color: white;
    }

    .main-header h1 {
        font-size: 2.5rem;
        font-weight: 700;
        margin-bottom: 0.5rem;
        background: linear-gradient(90deg, #00d2ff, #3a7bd5);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }

    .main-header p {
        font-size: 1.1rem;
        opacity: 0.8;
    }

    .metric-card {
        background: linear-gradient(145deg, #1e1e2e, #2a2a3e);
        padding: 1.5rem;
        border-radius: 12px;
        border-left: 4px solid;
        margin-bottom: 1rem;
        color: white;
    }

    .metric-card.fiber {
        border-left-color: #00d2ff;
    }

    .metric-card.station {
        border-left-color: #7c3aed;
    }

    .metric-card.cost {
        border-left-color: #10b981;
    }

    .metric-card h3 {
        font-size: 0.9rem;
        opacity: 0.7;
        margin-bottom: 0.5rem;
        text-transform: uppercase;
        letter-spacing: 1px;
    }

    .metric-card .value {
        font-size: 1.8rem;
        font-weight: 700;
    }

    .metric-card .detail {
        font-size: 0.85rem;
        opacity: 0.6;
        margin-top: 0.3rem;
    }

    .status-badge {
        display: inline-block;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 0.8rem;
        font-weight: 600;
    }

    .status-available {
        background: rgba(16, 185, 129, 0.2);
        color: #10b981;
    }

    .status-unavailable {
        background: rgba(239, 68, 68, 0.2);
        color: #ef4444;
    }

    .chat-container {
        background: #1a1a2e;
        border-radius: 12px;
        padding: 1rem;
        max-height: 500px;
        overflow-y: auto;
    }

    .ai-summary {
        background: linear-gradient(145deg, #1e293b, #0f172a);
        border: 1px solid #334155;
        border-radius: 12px;
        padding: 1.5rem;
        margin-top: 1rem;
        color: #e2e8f0;
        line-height: 1.6;
    }

    .ai-summary::before {
        content: "🤖 AI Analiz Ozeti";
        display: block;
        font-weight: 600;
        margin-bottom: 0.8rem;
        color: #38bdf8;
        font-size: 1rem;
    }

    div[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0f0c29, #1a1a2e);
    }
</style>
""", unsafe_allow_html=True)


def check_backend_health():
    """Backend sağlık kontrolü"""
    try:
        resp = requests.get(f"{BACKEND_URL}/api/health", timeout=5)
        return resp.status_code == 200
    except Exception:
        return False


def analyze_by_address(address: str) -> dict | None:
    """Adres ile analiz yap"""
    try:
        resp = requests.post(
            f"{BACKEND_URL}/api/analyze/address",
            json={"address": address},
            timeout=30
        )
        if resp.status_code == 200:
            return resp.json()
        else:
            st.error(f"Hata: {resp.json().get('detail', 'Bilinmeyen hata')}")
            return None
    except requests.ConnectionError:
        st.error("Backend sunucusuna baglanilamiyor. Lutfen sunucunun calistigini kontrol edin.")
        return None
    except Exception as e:
        st.error(f"Beklenmeyen hata: {e}")
        return None


def analyze_by_coords(lat: float, lon: float) -> dict | None:
    """Koordinat ile analiz yap"""
    try:
        resp = requests.post(
            f"{BACKEND_URL}/api/analyze/coordinates",
            json={"latitude": lat, "longitude": lon},
            timeout=30
        )
        if resp.status_code == 200:
            return resp.json()
        else:
            st.error(f"Hata: {resp.json().get('detail', 'Bilinmeyen hata')}")
            return None
    except requests.ConnectionError:
        st.error("Backend sunucusuna baglanilamiyor.")
        return None


def chat_with_ai(message: str) -> dict | None:
    """AI chatbot ile konuş"""
    try:
        resp = requests.post(
            f"{BACKEND_URL}/api/chat",
            json={"message": message},
            timeout=30
        )
        if resp.status_code == 200:
            return resp.json()
        return None
    except Exception:
        return None


def render_header():
    """Ana başlık"""
    st.markdown("""
    <div class="main-header">
        <h1>📡 TelekomAI</h1>
        <p>AI Destekli Telekomunikasyon Altyapi Erisebilirlik Analiz Sistemi</p>
    </div>
    """, unsafe_allow_html=True)


def render_results(data: dict):
    """Analiz sonuçlarını göster"""
    from components.map_view import render_map
    from components.results_panel import render_metrics

    col1, col2 = st.columns([3, 2])

    with col1:
        st.subheader("🗺️ Harita Gorunumu")
        render_map(data)

    with col2:
        st.subheader("📊 Analiz Sonuclari")
        render_metrics(data)

    # AI Özeti
    if data.get("ai_summary"):
        st.markdown(f"""
        <div class="ai-summary">
            {data['ai_summary']}
        </div>
        """, unsafe_allow_html=True)

    # Analiz süresi
    if data.get("analysis_time_ms"):
        st.caption(f"⚡ Analiz suresi: {data['analysis_time_ms']:.0f} ms")


def main():
    """Ana uygulama"""
    render_header()

    # Sidebar
    with st.sidebar:
        st.markdown("### ⚙️ Ayarlar")

        # Backend durumu
        backend_ok = check_backend_health()
        if backend_ok:
            st.success("✅ Backend bagli")
        else:
            st.error("❌ Backend baglanamadi")
            st.info(f"URL: {BACKEND_URL}")

        st.divider()

        # Analiz modu
        mode = st.radio(
            "Analiz Modu",
            ["💬 Chatbot (Dogal Dil)", "📍 Adres Girisi", "🌐 Koordinat Girisi"],
            index=0
        )

        st.divider()
        st.markdown("""
        ### 📖 Hakkinda
        Bu sistem, musterilerin fiber internet  
        ve baz istasyonu erisimini AI ile  
        otomatik analiz eder.

        **Teknolojiler:**
        - 🧠 Groq + DeepSeek AI
        - 🗺️ OpenStreetMap
        - 📊 Shapely Mekansal Analiz
        - 💾 HDF5 Veri Deposu
        """)

    # Ana içerik
    if "💬" in mode:
        from components.chat_interface import render_chat
        render_chat(chat_with_ai, render_results)

    elif "📍" in mode:
        st.subheader("📍 Adres ile Analiz")
        address = st.text_input(
            "Adres girin:",
            placeholder="Ornek: Besiktas, Istanbul veya Taksim Meydani",
            key="address_input"
        )

        if st.button("🔍 Analiz Et", type="primary", use_container_width=True):
            if address:
                with st.spinner("Analiz yapiliyor..."):
                    result = analyze_by_address(address)
                    if result:
                        render_results(result)
            else:
                st.warning("Lutfen bir adres girin.")

    elif "🌐" in mode:
        st.subheader("🌐 Koordinat ile Analiz")
        col1, col2 = st.columns(2)
        with col1:
            lat = st.number_input("Enlem (Latitude)", value=41.0370, format="%.4f")
        with col2:
            lon = st.number_input("Boylam (Longitude)", value=28.9850, format="%.4f")

        if st.button("🔍 Analiz Et", type="primary", use_container_width=True):
            with st.spinner("Analiz yapiliyor..."):
                result = analyze_by_coords(lat, lon)
                if result:
                    render_results(result)


if __name__ == "__main__":
    main()
