"""
Sonuç Paneli - Metrik kartlar ve analiz sonuçları gösterimi
"""
import streamlit as st


def render_metrics(data: dict):
    """Analiz sonuçlarını metrik kartlar olarak gösterir"""

    fiber = data.get("fiber", {})
    bs = data.get("base_station", {})
    cost = data.get("cost_estimate", {})

    # Fiber Bilgisi
    fiber_dist = fiber.get("nearest_fiber_distance_m", -1)
    fiber_available = fiber.get("fiber_available", False)
    status_class = "status-available" if fiber_available else "status-unavailable"
    status_text = "Uygun" if fiber_available else "Uygun Degil"

    st.markdown(f"""
    <div class="metric-card fiber">
        <h3>🔵 Fiber Internet</h3>
        <div class="value">{fiber_dist:.0f} m</div>
        <div class="detail">{fiber.get('fiber_line_name', '')}</div>
        <div style="margin-top: 8px;">
            <span class="status-badge {status_class}">{status_text}</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Baz İstasyonu Bilgisi
    bs_dist = bs.get("nearest_station_distance_m", -1)
    signal = bs.get("signal_strength", "Bilinmiyor")

    signal_colors = {
        "Cok Iyi": "#10b981",
        "Iyi": "#22c55e",
        "Orta": "#eab308",
        "Zayif": "#f97316",
        "Cok Zayif": "#ef4444"
    }
    signal_color = signal_colors.get(signal, "#94a3b8")

    st.markdown(f"""
    <div class="metric-card station">
        <h3>📡 Baz Istasyonu</h3>
        <div class="value">{bs_dist:.0f} m</div>
        <div class="detail">{bs.get('station_name', '')}</div>
        <div style="margin-top: 8px;">
            <span style="color: {signal_color}; font-weight: 600;">
                Sinyal: {signal}
            </span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Maliyet Tahmini
    install_cost = cost.get("fiber_installation_cost_tl", 0)
    monthly = cost.get("monthly_subscription_tl", 0)

    st.markdown(f"""
    <div class="metric-card cost">
        <h3>💰 Maliyet Tahmini</h3>
        <div class="value">{install_cost:,.0f} ₺</div>
        <div class="detail">Tahmini kurulum maliyeti</div>
        <div style="margin-top: 8px; opacity: 0.7;">
            Aylik abone: {monthly:,.0f} ₺
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Adres bilgisi
    if data.get("address"):
        st.markdown(f"""
        <div style="background: #1e293b; padding: 1rem; border-radius: 8px; 
                    margin-top: 0.5rem; color: #94a3b8; font-size: 0.85rem;">
            📍 <strong>{data['address']}</strong>
        </div>
        """, unsafe_allow_html=True)
