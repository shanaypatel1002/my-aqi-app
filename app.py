import streamlit as st
import pandas as pd
import numpy as np
import folium
from streamlit_folium import st_folium
import requests
from datetime import datetime

# --- 1. CELESTIAL THEME ENGINE ---
# Today: March 16, 2026 -> Waning Crescent
moon_phase = "Waning Crescent"
illumination = "10%"

# Dynamic CSS based on the moon
st.set_page_config(page_title="AQI Global: Lunar Sync", page_icon="🌙", layout="wide")

st.markdown(f"""
<style>
    .main {{ background-color: #05070a; color: #aeb9cc; }}
    /* Glassmorphism sidebar */
    [data-testid="stSidebar"] {{ background-color: #0a0c12; border-right: 1px solid #1c2230; }}
    /* Metric Cards with Glowing Borders */
    div[data-testid="stMetric"] {{
        background: rgba(22, 26, 35, 0.7);
        border: 1px solid #3b4252;
        box-shadow: 0 0 15px rgba(129, 161, 193, 0.1);
        border-radius: 15px;
        padding: 20px;
    }}
    .moon-display {{
        text-align: center;
        padding: 25px;
        background: radial-gradient(circle at center, #1e2536 0%, #05070a 100%);
        border-radius: 50%;
        width: 150px;
        height: 150px;
        margin: 0 auto 20px auto;
        border: 1px solid #4c566a;
    }}
</style>
""", unsafe_allow_html=True)

# --- 2. CONFIG & API ---
API_TOKEN = "3189daf6bfa6423304ecb9504b18567cf40bc0ab" # <--- Ensure your token is here

cities = {
    "Delhi": {"lat": 28.6139, "lon": 77.2090, "sites": ["Central Vista", "Metro Phase IV"]},
    "Mumbai": {"lat": 19.0760, "lon": 72.8777, "sites": ["Coastal Road", "Aqua Line Metro"]},
    "Bengaluru": {"lat": 12.9716, "lon": 77.5946, "sites": ["Peripheral Ring Road", "Airport T2"]},
}

# --- 3. SIDEBAR LUNAR PANEL ---
with st.sidebar:
    st.markdown(f"""
    <div class="moon-display">
        <h1 style="margin: 15px 0 0 0; font-size: 50px;">🌙</h1>
    </div>
    <h3 style="text-align:center;">{moon_phase}</h3>
    <p style="text-align:center; color:#81a1c1;">Illumination: {illumination}</p>
    """, unsafe_allow_html=True)
    st.markdown("---")
    mode = st.radio("Display Mode:", ["📡 Official Laser Data", "🔮 Lunar AI Simulation"])
    selected_city = st.selectbox("Select Metro:", list(cities.keys()))

# --- 4. MAIN INTERFACE ---
st.title(f"🔭 {selected_city} Environmental Intel")
st.caption(f"Lunar Sync Active: Adjusting for {moon_phase} atmospheric stability.")

if mode == "📡 Official Laser Data":
    # Fetch real data from stations
    url = f"https://api.waqi.info/feed/{selected_city}/?token={API_TOKEN}"
    r = requests.get(url).json()
    
    if r['status'] == 'ok':
        data = r['data']
        m_col, d_col = st.columns([2, 1])
        
        with m_col:
            m = folium.Map(location=[cities[selected_city]['lat'], cities[selected_city]['lon']], zoom_start=12, tiles="CartoDB dark_matter")
            folium.CircleMarker([cities[selected_city]['lat'], cities[selected_city]['lon']], radius=100, color="#5e81ac", fill=True, opacity=0.4).add_to(m)
            st_folium(m, height=400, width="100%")
            
        with d_col:
            st.metric("Station AQI", data['aqi'])
            st.metric("PM 2.5 (Real-time)", f"{data['iaqi'].get('pm25', {}).get('v', 'N/A')} µg")
            st.markdown("---")
            st.write("🏗️ **Active Construction Sites:**")
            for site in cities[selected_city]['sites']:
                st.info(site)
    else:
        st.error("Please insert your API Token to see official laser data.")

else:
    # --- LUNAR AI SIMULATOR ---
    st.subheader("🔮 Waning Crescent Forecast Model")
    st.write("During a Waning Crescent, nighttime cooling is maximized. This increases the 'Inversion Effect'.")
    
    c1, c2 = st.columns(2)
    with c1:
        st.write("📊 **Weather Variables**")
        temp_drop = st.slider("Nighttime Temp Drop (°C)", 0, 15, 5)
        wind = st.slider("Surface Wind (km/h)", 0, 30, 8)
    with c2:
        st.write("🚦 **Urban Variables**")
        const_dust = st.slider("Construction Intensity", 1, 10, 6)
        traffic = st.slider("Traffic Volume", 1, 10, 3)

    # Simulation Math: Waning Crescent increases the base pollution weight
    lunar_weight = 45 # Heavy stagnation penalty
    base_aqi = 80
    final_aqi = base_aqi + lunar_weight + (const_dust * 10) + (traffic * 7) - (wind * 2) - (temp_drop * 1.5)
    
    st.markdown("---")
    st.metric("Simulated Night AQI", int(final_aqi), delta=f"Lunar Stagnation: +{lunar_weight}")
    
    if final_aqi > 200:
        st.error("☠️ **Inversion Alert:** The waning moon's clear skies are trapping pollutants. High hazard.")