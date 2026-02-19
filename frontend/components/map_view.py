"""
Harita Görünümü - Folium ile interaktif harita
"""
import streamlit as st
import folium
from streamlit_folium import st_folium


def render_map(data: dict):
    """Analiz sonuçlarını harita üzerinde gösterir"""

    lat = data.get("latitude", 37.8480)
    lon = data.get("longitude", 27.8400)

    # Harita oluştur
    m = folium.Map(
        location=[lat, lon],
        zoom_start=14,
        tiles="CartoDB dark_matter"
    )

    # Müşteri konumu (kırmızı işaret)
    folium.Marker(
        [lat, lon],
        popup=f"<b>Musteri Konumu</b><br>{data.get('address', '')}",
        tooltip="Musteri",
        icon=folium.Icon(color="red", icon="home", prefix="fa")
    ).add_to(m)

    # Fiber hat çizgisi
    fiber = data.get("fiber", {})
    fiber_coords = fiber.get("fiber_line_coords", [])
    if fiber_coords:
        # Koordinatlar [lon, lat] formatında, Folium [lat, lon] istiyor
        line_points = [[c[1], c[0]] for c in fiber_coords]
        folium.PolyLine(
            line_points,
            color="#00d2ff",
            weight=4,
            opacity=0.8,
            popup=f"<b>{fiber.get('fiber_line_name', 'Fiber Hat')}</b><br>"
                  f"Mesafe: {fiber.get('nearest_fiber_distance_m', 0):.0f}m",
            tooltip=fiber.get("fiber_line_name", "Fiber Hat")
        ).add_to(m)

    # Baz istasyonu işareti
    bs = data.get("base_station", {})
    bs_lat = bs.get("station_lat", 0)
    bs_lon = bs.get("station_lon", 0)
    if bs_lat and bs_lon:
        folium.Marker(
            [bs_lat, bs_lon],
            popup=f"<b>{bs.get('station_name', 'Baz Istasyonu')}</b><br>"
                  f"Mesafe: {bs.get('nearest_station_distance_m', 0):.0f}m<br>"
                  f"Sinyal: {bs.get('signal_strength', '')}",
            tooltip=bs.get("station_name", "Baz Istasyonu"),
            icon=folium.Icon(color="purple", icon="signal", prefix="fa")
        ).add_to(m)

        # Baz istasyonu kapsama alanı çemberi
        folium.Circle(
            [bs_lat, bs_lon],
            radius=1500,
            color="#7c3aed",
            fill=True,
            fill_opacity=0.1,
            popup="Kapsama Alani (~1.5km)"
        ).add_to(m)

        # Müşteri - baz istasyonu arası çizgi
        folium.PolyLine(
            [[lat, lon], [bs_lat, bs_lon]],
            color="#7c3aed",
            weight=2,
            dash_array="10",
            opacity=0.6
        ).add_to(m)

    # Müşteri - fiber hat arası çizgi (en yakın noktaya)
    if fiber_coords:
        # Basit yaklaşım: ilk koordinata çiz
        nearest_fiber_point = fiber_coords[0]
        folium.PolyLine(
            [[lat, lon], [nearest_fiber_point[1], nearest_fiber_point[0]]],
            color="#00d2ff",
            weight=2,
            dash_array="10",
            opacity=0.6
        ).add_to(m)

    # Haritayı göster
    st_folium(m, width=None, height=500, use_container_width=True)
