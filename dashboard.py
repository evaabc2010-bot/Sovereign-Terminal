import streamlit as st
import pandas as pd
import json
import os
import requests
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
import random

# --- CONFIGURATION SYSTÈME ---
st.set_page_config(page_title="SOVEREIGN APEX v7.0", page_icon="🏛️", layout="wide")

# --- INITIALISATION SESSION ---
if 'cookies_accepted' not in st.session_state:
    st.session_state.cookies_accepted = False

# --- CHARGEMENT DES DONNÉES ---
def load_vault_data(filename):
    path = f"vault/{filename}"
    if os.path.exists(path):
        try:
            with open(path, "r") as f: return json.load(f)
        except: return None
    return None

live_data = load_vault_data("news_intel.json") # Simulation ou API
satoshi_alert = load_vault_data("satoshi_alert.json")

# --- DESIGN SYSTEM : CYBER-GOLD & DEEP NEON ---
st.markdown(f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@300;500;700&display=swap');

    :root {{ 
        --gold: #e8a020; --quantum: #00d4ff; --bg: #030406; 
        --card: #0a0c10; --border: #1c1f26; --alert: {"#ff3d5a" if satoshi_alert else "#e8a020"}; 
    }}

    html, body, [data-testid="stAppViewContainer"] {{ 
        background-color: var(--bg) !important; color: #d0cfc8; font-family: 'JetBrains Mono', monospace; 
    }}

    /* Sidebar futuriste */
    [data-testid="stSidebar"] {{ 
        background-color: #07080a !important; border-right: 1px solid var(--border); 
    }}

    /* Métriques avec effet de glow */
    div[data-testid="stMetricValue"] {{ 
        color: var(--gold) !important; font-weight: 700 !important; text-shadow: 0 0 10px rgba(232, 160, 32, 0.3); 
    }}
    
    .stMetric {{ 
        background: var(--card) !important; border: 1px solid var(--border) !important; 
        border-radius: 4px !important; transition: 0.3s;
    }}
    .stMetric:hover {{ border-color: var(--gold) !important; transform: translateY(-2px); }}

    /* Status Bar Haute */
    .status-bar {{ 
        padding: 8px; background: rgba(10, 12, 16, 0.9); border-bottom: 1px solid var(--alert); 
        font-size: 10px; color: var(--alert); text-align: center; letter-spacing: 4px;
        backdrop-filter: blur(10px);
    }}

    /* Section Headers */
    .section-header {{ 
        border-left: 3px solid var(--gold); padding-left: 15px; margin: 30px 0 15px 0;
        font-size: 14px; font-weight: 700; color: #fff; text-transform: uppercase; letter-spacing: 2px;
    }}

    /* News Cards */
    .news-card {{ 
        background: #0d0f14; padding: 15px; border: 1px solid var(--border); 
        margin-bottom: 10px; border-left: 2px solid var(--quantum); 
    }}

    /* Cookie Banner */
    .cookie-banner {{ 
        position: fixed; bottom: 20px; right: 20px; width: 350px; background: #0a0c10; 
        border: 1px solid var(--gold); padding: 20px; z-index: 10000; box-shadow: 0 10px 30px rgba(0,0,0,0.5);
    }}
    </style>
    """, unsafe_allow_html=True)

# --- BANNIÈRE COOKIE (Version Flottante Discrète) ---
if not st.session_state.cookies_accepted:
    st.markdown("""
    <div class="cookie-banner">
        <p style="font-size:12px; margin-bottom:15px;">🏛️ <b>COMPLIANCE PROTOCOL</b><br>Ce terminal utilise des cookies de session pour sécuriser vos flux de données souverains.</p>
    </div>
    """, unsafe_allow_html=True)
    if st.button("AUTHORIZE SESSION"):
        st.session_state.cookies_accepted = True
        st.rerun()

# --- BARRE DE STATUT ---
st.markdown(f'<div class="status-bar">SYSTEM: {"CRITICAL" if satoshi_alert else "NOMINAL"} | NODE: SOLANA-MAINNET | ENCRYPTION: PQC-AES-256</div>', unsafe_allow_html=True)

# --- NAVIGATION SIDEBAR ---
with st.sidebar:
    st.markdown(f"<h1 style='color:var(--gold); font-size:22px;'>SOVEREIGN v7.0</h1>", unsafe_allow_html=True)
    st.caption("APEX PIONEER TERMINAL")
    st.markdown("---")
    page = st.radio("SELECT MODULE", ["📊 EXECUTIVE SUMMARY", "🌎 GEOPOLITICAL MAP", "📡 ALPHA SIGNALS", "📈 SAAS ARCHITECTURE", "⚖️ COMPLIANCE"])
    st.markdown("---")
    if st.button("🔴 KILL-SWITCH"): st.error("TERMINATED")

# --- PAGE 1 : EXECUTIVE SUMMARY ---
if page == "📊 EXECUTIVE SUMMARY":
    st.markdown('<div class="section-header">Financial Authority Metrics</div>', unsafe_allow_html=True)
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("NET WORTH", "$852,400", "+12.4%")
    c2.metric("SOL LIQUIDITY", "1,450.22", "STABLE")
    c3.metric("SAAS REVENUE", "$31,880", "+8%")
    c4.metric("ALPHA SCORE", "94/100", "OPTIMAL")

    st.markdown('<div class="section-header">Market Pulse</div>', unsafe_allow_html=True)
    pulse_data = pd.DataFrame({"Asset": ["SOL", "JUP", "BTC"], "PnL": ["+11%", "+32%", "+4%"]})
    st.table(pulse_data)

# --- PAGE 2 : GEOPOLITICAL MAP ---
elif page == "🌎 GEOPOLITICAL MAP":
    st.markdown('<div class="section-header">Global Capital Flow Analysis</div>', unsafe_allow_html=True)
    geo_data = pd.DataFrame({
        'City': ['NY', 'London', 'Singapore', 'Tokyo', 'Dubai'],
        'Lat': [40.71, 51.50, 1.35, 35.67, 25.20], 'Lon': [-74.00, -0.12, 103.81, 139.65, 55.27],
        'Volume': [100, 85, 95, 70, 90],
        'Type': ['Exchange', 'Banking', 'Whale', 'Retail', 'Capital']
    })
    fig = px.scatter_geo(geo_data, lat='Lat', lon='Lon', size='Volume', color='Type', 
                         projection="orthographic", color_discrete_sequence=['#e8a020', '#00d4ff'])
    fig.update_geos(showcountries=True, countrycolor="#1c1f26", landcolor="#05070b", oceancolor="#020305")
    fig.update_layout(margin=dict(l=0, r=0, t=0, b=0), paper_bgcolor='rgba(0,0,0,0)', height=600)
    st.plotly_chart(fig, use_container_width=True)

# --- PAGE 3 : ALPHA SIGNALS ---
elif page == "📡 ALPHA SIGNALS":
    st.markdown('<div class="section-header">Technical Intelligence Feed</div>', unsafe_allow_html=True)
    col1, col2 = st.columns([2, 1])
    with col1:
        st.markdown('<div class="news-card"><b>[QUANTUM LEAK]</b> NIST final standards deployed. Update wallets.</div>', unsafe_allow_html=True)
        st.markdown('<div class="news-card"><b>[WHALE ALERT]</b> 10,000 SOL moved from unknown to Binance.</div>', unsafe_allow_html=True)
    with col2:
        st.subheader("Velocity")
        st.indicator = go.Figure(go.Indicator(mode="gauge+number", value=82, gauge={'bar':{'color':"#e8a020"}}))
        st.indicator.update_layout(height=250, paper_bgcolor='rgba(0,0,0,0)', font={'color':"white"})
        st.plotly_chart(st.indicator, use_container_width=True)

# --- PAGE 4 : SAAS ARCHITECTURE ---
elif page == "📈 SAAS ARCHITECTURE":
    st.markdown('<div class="section-header">Revenue & Licensing</div>', unsafe_allow_html=True)
    st.line_chart(pd.DataFrame([8000, 16000, 24000, 31880]))
    tier = st.selectbox("License Tier", ["Lite", "Pro", "Elite"])
    if st.button("Generate Activation Key"):
        st.code(f"SOV-{tier.upper()}-{random.randint(1000,9999)}")

# --- PAGE 5 : COMPLIANCE ---
elif page == "⚖️ COMPLIANCE":
    st.markdown('<div class="section-header">Legal Framework & Sovereignty</div>', unsafe_allow_html=True)
    with st.expander("Mentions Légales"):
        st.write("Sovereign Apex Technologies - Private Infrastructure.")
    with st.expander("Terms of Service (CGU)"):
        st.write("Usage strictement réservé aux détenteurs de licence Elite.")
    with st.expander("Privacy Policy (RGPD)"):
        st.write("Zero-Knowledge Storage. Vos données ne quittent jamais ce terminal.")
    with st.expander("Cookie Policy"):
        st.write("Cookies techniques uniquement pour la session.")

st.sidebar.markdown("---")
st.sidebar.caption(f"System Time: {datetime.now().strftime('%H:%M:%S')}")