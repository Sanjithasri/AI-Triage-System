import streamlit as st
import pandas as pd
import numpy as np
import time
import math

st.set_page_config(page_title="AI Wearable Geofence Monitor - Zenith", layout="wide")

# Custom Styling for Wearable Screen
st.markdown("""
<style>
    .card-dark {
        background-color: #1E293B;
        border: 1px solid #334155;
        border-radius: 16px;
        padding: 20px;
        margin-bottom: 16px;
    }
    .status-safe {
        color: #10B981;
        font-weight: bold;
        font-size: 22px;
    }
    .status-alert {
        color: #EF4444;
        font-weight: bold;
        font-size: 22px;
    }
</style>
""", unsafe_allow_html=True)

st.title("📡 Caregiver AI Wearable & Geofence Tracker")
st.caption("SSN College of Engineering — Real-time GPS Patient Wandering & Safety Monitoring")

# Session state check for wearable patient
if "wearable_patient" not in st.session_state:
    st.session_state.wearable_patient = {
        "name": "Alex Pandian",
        "device_id": "WRB-9942",
        "status": "safe",
        "battery": 0.82,
        "lat": 12.91345,
        "lng": 80.21784,
        "safe_radius": 150.0,
        "address": "SSN Campus, Kalavakkam, Tamil Nadu 603110",
        "last_updated": "10:35 AM",
        "contacts": [
            {"name": "Caregiver (Primary)", "phone": "+91 98765 43210"},
            {"name": "SSN Medical Room", "phone": "+91 44 2746 9700"}
        ],
        "history": [
            {"time": "10:05 AM", "status": "safe", "address": "SSN Admin Block, Kalavakkam", "lat": 12.91345, "lng": 80.21784},
            {"time": "10:12 AM", "status": "safe", "address": "SSN Central Library, Kalavakkam", "lat": 12.91350, "lng": 80.21790},
            {"time": "10:20 AM", "status": "warning", "address": "OMR Road Junction, Kalavakkam", "lat": 12.91520, "lng": 80.21950},
            {"time": "10:35 AM", "status": "safe", "address": "SSN ECE Department, Kalavakkam", "lat": 12.91345, "lng": 80.21784}
        ]
    }

w = st.session_state.wearable_patient

# Top Summary Header Cards
c1, c2, c3, c4 = st.columns(4)

with c1:
    st.markdown(f"### 👤 Patient Name\n**{w['name']}**  \n`Device ID: {w['device_id']}`")

with c2:
    if w["status"] == "safe":
        st.markdown("### 🟢 Status\n<span class='status-safe'>SAFE</span>  \nInside Geofence", unsafe_allow_html=True)
    else:
        st.markdown("### 🔴 Status\n<span class='status-alert'>WANDERING ALARM</span>  \nGeofence Violated", unsafe_allow_html=True)

with c3:
    batt_pct = int(w["battery"] * 100)
    st.metric("🔋 Battery Level", f"{batt_pct}%", delta="Healthy" if batt_pct > 20 else "Low Battery")

with c4:
    st.metric("🎯 Geofence Radius", f"{int(w['safe_radius'])} meters", delta="SSN Campus Center")

st.divider()

# Wandering Alert Notification Banner if active
if w["status"] == "warning":
    st.error(f"""
    🚨 **CRITICAL CARE GIVER ALERT: POSSIBLE PATIENT WANDERING DETECTED!**  
    **Patient:** {w['name']}  
    **Location:** {w['address']}  
    **Coordinates:** {w['lat']:.5f}, {w['lng']:.5f}  
    **Geofence Perimeter:** Exceeded {int(w['safe_radius'])}m safe boundary!
    """)
    col_a1, col_a2 = st.columns(2)
    with col_a1:
        if st.button("📞 Call Primary Caregiver (+91 98765 43210)", use_container_width=True):
            st.info("📲 Simulating call to Caregiver (+91 98765 43210)... Calling...")
    with col_a2:
        if st.button("✅ Resolve Alert & Return Patient to Safe Zone", use_container_width=True):
            w["status"] = "safe"
            w["lat"] = 12.91345
            w["lng"] = 80.21784
            w["address"] = "SSN Campus, Kalavakkam, Tamil Nadu 603110"
            st.success("✅ Alert resolved! Patient returned to Safe Status.")
            st.rerun()

# Interactive Map & Controls Row
col_map, col_ctrl = st.columns([2, 1])

with col_map:
    st.subheader("🗺️ Live Map Tracking Canvas")
    
    # Calculate relative SVG coordinates
    center_lat, center_lng = 12.91345, 80.21784
    lat_diff = w["lat"] - center_lat
    lng_diff = w["lng"] - center_lng
    
    px_x = 350 + (lng_diff * 90000)
    px_y = 200 - (lat_diff * 90000)
    
    geo_r = (w["safe_radius"] / 150.0) * 80
    marker_color = "#10B981" if w["status"] == "safe" else "#EF4444"
    
    svg_html = f"""
    <div style="background-color:#0F172A; border:2px solid #334155; border-radius:16px; padding:10px; text-align:center;">
        <svg width="100%" height="400" viewBox="0 0 700 400" xmlns="http://www.w3.org/2000/svg">
            <!-- Background Map Grid -->
            <rect width="700" height="400" fill="#0F172A" rx="12"/>
            
            <!-- Roads -->
            <line x1="320" y1="0" x2="320" y2="400" stroke="#1E293B" stroke-width="24"/>
            <line x1="320" y1="0" x2="320" y2="400" stroke="#334155" stroke-width="2"/>
            
            <line x1="0" y1="120" x2="700" y2="140" stroke="#1E293B" stroke-width="20"/>
            <line x1="0" y1="120" x2="700" y2="140" stroke="#334155" stroke-width="2"/>
            
            <line x1="0" y1="280" x2="700" y2="260" stroke="#1E293B" stroke-width="20"/>
            <line x1="0" y1="280" x2="700" y2="260" stroke="#334155" stroke-width="2"/>
            
            <!-- Campus Buildings -->
            <rect x="180" y="70" width="100" height="45" fill="#1E293B" stroke="#334155" rx="6"/>
            <text x="230" y="97" fill="#94A3B8" font-size="12" font-weight="bold" text-anchor="middle">SSN Admin</text>
            
            <rect x="420" y="80" width="110" height="45" fill="#1E293B" stroke="#334155" rx="6"/>
            <text x="475" y="107" fill="#94A3B8" font-size="12" font-weight="bold" text-anchor="middle">Central Library</text>
            
            <rect x="420" y="240" width="110" height="45" fill="#1E293B" stroke="#334155" rx="6"/>
            <text x="475" y="267" fill="#94A3B8" font-size="12" font-weight="bold" text-anchor="middle">SSN ECE Dept</text>
            
            <rect x="160" y="230" width="110" height="45" fill="#1E293B" stroke="#334155" rx="6"/>
            <text x="215" y="257" fill="#94A3B8" font-size="12" font-weight="bold" text-anchor="middle">Sports Complex</text>
            
            <!-- Geofence Circle Boundary -->
            <circle cx="350" cy="200" r="{geo_r}" fill="#10B981" fill-opacity="0.1" stroke="#10B981" stroke-width="2" stroke-dasharray="6,4"/>
            
            <!-- Patient Location Pulse & Dot -->
            <circle cx="{px_x}" cy="{px_y}" r="22" fill="{marker_color}" fill-opacity="0.25">
                <animate attributeName="r" values="10;28;10" dur="2s" repeatCount="indefinite"/>
                <animate attributeName="fill-opacity" values="0.4;0.05;0.4" dur="2s" repeatCount="indefinite"/>
            </circle>
            <circle cx="{px_x}" cy="{px_y}" r="10" fill="#FFFFFF"/>
            <circle cx="{px_x}" cy="{px_y}" r="7" fill="{marker_color}"/>
            
            <!-- Map Legend -->
            <rect x="15" y="15" width="220" height="35" fill="#1E293B" fill-opacity="0.9" rx="8" stroke="#334155"/>
            <circle cx="30" cy="32" r="6" fill="{marker_color}"/>
            <text x="45" y="36" fill="#F8FAFC" font-size="12" font-weight="bold">Patient: {w['name']}</text>
        </svg>
    </div>
    """
    st.components.v1.html(svg_html, height=430)

with col_ctrl:
    st.subheader("⚙️ Caregiver Controls")
    
    # Geofence Slider
    new_radius = st.slider("Configure Safe Zone Radius (meters)", min_value=50.0, max_value=1000.0, value=float(w["safe_radius"]), step=25.0)
    if new_radius != w["safe_radius"]:
        w["safe_radius"] = new_radius
        st.success(f"Geofence updated to {int(new_radius)} meters.")
    
    st.markdown("---")
    st.markdown("### 🧪 Developer Simulation Controls")
    st.caption("Trigger simulated events to test caregiver alerts and geofence enforcement.")
    
    if st.button("🚨 Simulate Patient Wandering Event", use_container_width=True):
        w["status"] = "warning"
        w["lat"] = 12.91720
        w["lng"] = 80.22150
        w["address"] = "Outside Geofence, OMR Highway, Kalavakkam, TN 603110"
        w["history"].insert(0, {
            "time": time.strftime("%I:%M %p"),
            "status": "warning",
            "address": w["address"],
            "lat": w["lat"],
            "lng": w["lng"]
        })
        st.rerun()

    if st.button("🟢 Return Patient to Safe Zone Center", use_container_width=True):
        w["status"] = "safe"
        w["lat"] = 12.91345
        w["lng"] = 80.21784
        w["address"] = "SSN Campus, Kalavakkam, Tamil Nadu 603110"
        w["history"].insert(0, {
            "time": time.strftime("%I:%M %p"),
            "status": "safe",
            "address": w["address"],
            "lat": w["lat"],
            "lng": w["lng"]
        })
        st.rerun()

st.divider()

# History & Contacts Section
col_hist, col_cnt = st.columns([2, 1])

with col_hist:
    st.subheader("📜 Location History Logs")
    df_hist = pd.DataFrame(w["history"])
    st.dataframe(df_hist, use_container_width=True)

with col_cnt:
    st.subheader("📞 Emergency Contacts")
    for c in w["contacts"]:
        st.write(f"• **{c['name']}**: `{c['phone']}`")
