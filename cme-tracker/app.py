# ═══════════════════════════════════════════════════════════════════════
#  MedGlobal — Global Career Platform for Healthcare Professionals
#  Full-stack Streamlit Application
#  Deploy: streamlit run app.py
# ═══════════════════════════════════════════════════════════════════════

import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
from datetime import datetime, date, timedelta
import random
import json
import time

# ─── PAGE CONFIG ──────────────────────────────────────────────────────
st.set_page_config(
    page_title="MedGlobal — Healthcare Career Platform",
    page_icon="⚕️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── MASTER CSS ───────────────────────────────────────────────────────
def inject_css():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&family=Instrument+Serif:ital@0;1&family=JetBrains+Mono:wght@400;500&display=swap');

    :root {
        --bg:       #050E1C;
        --bg2:      #071326;
        --bg3:      #091830;
        --surface:  #0B1E3A;
        --surface2: #0E2445;
        --teal:     #0FD6B8;
        --teal2:    #0BB89D;
        --teal3:    #088A77;
        --ta10:     rgba(15,214,184,.10);
        --ta20:     rgba(15,214,184,.20);
        --ta35:     rgba(15,214,184,.35);
        --amber:    #F9B93A;
        --amber2:   #D49520;
        --crimson:  #FF4068;
        --green:    #22D3A0;
        --blue:     #4B8EF5;
        --purple:   #A078F8;
        --ink:      #E4EDF8;
        --ink2:     #94A8C4;
        --ink3:     #4A6080;
        --ink4:     #243450;
        --border:   rgba(15,214,184,.10);
        --border2:  rgba(15,214,184,.22);
    }

    html, body, [class*="css"], .stApp {
        font-family: 'Plus Jakarta Sans', sans-serif !important;
        background-color: var(--bg) !important;
        color: var(--ink) !important;
    }

    /* HIDE STREAMLIT DEFAULT ELEMENTS */
    #MainMenu, footer, header { visibility: hidden; }
    .stDeployButton { display: none; }
    .block-container { padding: 1.5rem 2rem 4rem !important; max-width: 1280px !important; }

    /* SIDEBAR */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0B1E3A, #071326) !important;
        border-right: 1px solid var(--border) !important;
    }
    [data-testid="stSidebar"] .block-container { padding: 1rem !important; }

    /* HEADINGS */
    h1, h2, h3, h4 {
        font-family: 'Plus Jakarta Sans', sans-serif !important;
        color: var(--ink) !important;
        letter-spacing: -0.03em !important;
    }
    h1 { font-size: 1.875rem !important; font-weight: 800 !important; }
    h2 { font-size: 1.5rem !important; font-weight: 700 !important; }
    h3 { font-size: 1.125rem !important; font-weight: 700 !important; }

    /* BUTTONS */
    .stButton > button {
        background: linear-gradient(135deg, var(--teal3), var(--teal)) !important;
        color: #fff !important;
        border: none !important;
        border-radius: 8px !important;
        font-weight: 700 !important;
        font-family: 'Plus Jakarta Sans', sans-serif !important;
        letter-spacing: 0.01em !important;
        padding: 0.6rem 1.4rem !important;
        transition: all 0.2s !important;
        font-size: 0.9rem !important;
    }
    .stButton > button:hover {
        box-shadow: 0 6px 24px var(--ta35) !important;
        transform: translateY(-1px) !important;
    }

    /* INPUTS */
    .stTextInput > div > div > input,
    .stSelectbox > div > div,
    .stTextArea > div > div > textarea,
    .stDateInput > div > div > input,
    .stNumberInput > div > div > input {
        background: #091830 !important;
        border: 1px solid var(--border) !important;
        border-radius: 8px !important;
        color: var(--ink) !important;
        font-family: 'Plus Jakarta Sans', sans-serif !important;
        font-size: 0.9375rem !important;
    }
    .stTextInput > div > div > input:focus,
    .stTextArea > div > div > textarea:focus {
        border-color: var(--teal3) !important;
        box-shadow: 0 0 0 2px rgba(15,214,184,0.12) !important;
    }

    /* SELECT BOX */
    .stSelectbox > div > div {
        background: #091830 !important;
        border: 1px solid var(--border) !important;
        border-radius: 8px !important;
    }

    /* LABELS */
    .stTextInput label, .stSelectbox label, .stTextArea label,
    .stDateInput label, .stNumberInput label, .stCheckbox label span {
        color: var(--ink2) !important;
        font-size: 0.8125rem !important;
        font-weight: 500 !important;
        letter-spacing: 0.04em !important;
        text-transform: uppercase !important;
        font-family: 'Plus Jakarta Sans', sans-serif !important;
    }

    /* METRIC */
    [data-testid="stMetric"] {
        background: linear-gradient(145deg, #0B1E3A, #071326) !important;
        border: 1px solid var(--border) !important;
        border-radius: 12px !important;
        padding: 1.25rem 1.5rem !important;
    }
    [data-testid="stMetric"] > div:first-child {
        color: var(--ink3) !important;
        font-size: 0.72rem !important;
        text-transform: uppercase !important;
        letter-spacing: 0.1em !important;
    }
    [data-testid="stMetricValue"] {
        color: var(--teal) !important;
        font-size: 2rem !important;
        font-weight: 800 !important;
        letter-spacing: -0.04em !important;
    }
    [data-testid="stMetricDelta"] { font-size: 0.8rem !important; }

    /* TABS */
    .stTabs [data-baseweb="tab-list"] {
        background: var(--surface) !important;
        border-radius: 10px !important;
        padding: 4px !important;
        border: 1px solid var(--border) !important;
        gap: 2px !important;
    }
    .stTabs [data-baseweb="tab"] {
        background: transparent !important;
        color: var(--ink2) !important;
        border-radius: 8px !important;
        padding: 8px 18px !important;
        font-size: 0.875rem !important;
        font-weight: 600 !important;
        border: none !important;
        transition: all 0.2s !important;
    }
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, var(--teal3), var(--teal)) !important;
        color: #fff !important;
    }
    .stTabs [data-baseweb="tab-panel"] {
        background: transparent !important;
        padding: 1.5rem 0 !important;
    }

    /* DATAFRAME */
    .stDataFrame { border-radius: 12px !important; overflow: hidden !important; border: 1px solid var(--border) !important; }

    /* EXPANDER */
    .stExpander {
        background: var(--surface) !important;
        border: 1px solid var(--border) !important;
        border-radius: 12px !important;
    }
    .stExpander > div > div > div > p { color: var(--ink) !important; }

    /* CHECKBOX */
    .stCheckbox > label > div[role="checkbox"] {
        background: var(--surface) !important;
        border: 2px solid var(--ink3) !important;
        border-radius: 5px !important;
    }

    /* FORM */
    [data-testid="stForm"] {
        background: linear-gradient(145deg, var(--surface), var(--bg2)) !important;
        border: 1px solid var(--border) !important;
        border-radius: 16px !important;
        padding: 1.5rem !important;
    }

    /* PROGRESS BAR */
    .stProgress > div > div > div {
        background: linear-gradient(90deg, var(--teal3), var(--teal)) !important;
        border-radius: 100px !important;
    }
    .stProgress > div > div {
        background: var(--bg3) !important;
        border-radius: 100px !important;
        height: 7px !important;
    }

    /* DIVIDER */
    hr { border-color: var(--border) !important; }

    /* SIDEBAR NAV RADIO */
    .stRadio > div > label > div:first-child { display: none !important; }
    .stRadio > div { display: flex !important; flex-direction: column !important; gap: 2px !important; }
    .stRadio > div > label {
        background: transparent !important;
        color: var(--ink2) !important;
        padding: 10px 14px !important;
        border-radius: 10px !important;
        cursor: pointer !important;
        transition: all 0.2s !important;
        font-size: 0.875rem !important;
        font-weight: 500 !important;
        border: 1px solid transparent !important;
        display: flex !important;
        align-items: center !important;
    }
    .stRadio > div > label:hover {
        background: rgba(14,36,69,.8) !important;
        color: var(--ink) !important;
    }

    /* INFO / WARNING / SUCCESS / ERROR boxes */
    .stAlert {
        border-radius: 10px !important;
        border: none !important;
        font-family: 'Plus Jakarta Sans', sans-serif !important;
    }

    /* PLOTLY CHART background */
    .js-plotly-plot .plotly .bg { fill: transparent !important; }

    /* SCROLLBAR */
    ::-webkit-scrollbar { width: 5px; height: 5px; }
    ::-webkit-scrollbar-track { background: var(--bg2); }
    ::-webkit-scrollbar-thumb { background: #088A77; border-radius: 4px; }

    /* CUSTOM CARD STYLES */
    .med-card {
        background: linear-gradient(145deg, #0B1E3A, #071326);
        border: 1px solid rgba(15,214,184,.10);
        border-radius: 14px;
        padding: 1.25rem 1.5rem;
        margin-bottom: 1rem;
        transition: all 0.2s;
    }
    .med-card:hover { border-color: rgba(15,214,184,.22); }
    .med-card-title {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.65rem;
        letter-spacing: 0.14em;
        text-transform: uppercase;
        color: var(--teal);
        margin-bottom: 1rem;
        display: block;
    }
    .pill-teal  { display:inline-block;background:rgba(15,214,184,.1);color:#0FD6B8;border:1px solid rgba(15,214,184,.2);padding:2px 10px;border-radius:100px;font-size:.65rem;font-weight:700;letter-spacing:.06em;text-transform:uppercase;margin:2px; }
    .pill-amber { display:inline-block;background:rgba(249,185,58,.1);color:#F9B93A;border:1px solid rgba(249,185,58,.22);padding:2px 10px;border-radius:100px;font-size:.65rem;font-weight:700;letter-spacing:.06em;text-transform:uppercase;margin:2px; }
    .pill-red   { display:inline-block;background:rgba(255,64,104,.1);color:#FF4068;border:1px solid rgba(255,64,104,.22);padding:2px 10px;border-radius:100px;font-size:.65rem;font-weight:700;letter-spacing:.06em;text-transform:uppercase;margin:2px; }
    .pill-green { display:inline-block;background:rgba(34,211,160,.1);color:#22D3A0;border:1px solid rgba(34,211,160,.22);padding:2px 10px;border-radius:100px;font-size:.65rem;font-weight:700;letter-spacing:.06em;text-transform:uppercase;margin:2px; }
    .pill-blue  { display:inline-block;background:rgba(75,142,245,.1);color:#4B8EF5;border:1px solid rgba(75,142,245,.22);padding:2px 10px;border-radius:100px;font-size:.65rem;font-weight:700;letter-spacing:.06em;text-transform:uppercase;margin:2px; }
    .pill-purple{ display:inline-block;background:rgba(160,120,248,.1);color:#A078F8;border:1px solid rgba(160,120,248,.22);padding:2px 10px;border-radius:100px;font-size:.65rem;font-weight:700;letter-spacing:.06em;text-transform:uppercase;margin:2px; }

    .eyebrow { font-family:'JetBrains Mono',monospace; font-size:.72rem; letter-spacing:.16em; text-transform:uppercase; color:#0FD6B8; margin-bottom:.5rem; display:block; }
    .big-title { font-size:2.25rem; font-weight:800; letter-spacing:-.04em; line-height:1.1; color:#E4EDF8; }
    .serif-em { font-family:'Instrument Serif',serif; font-style:italic; color:#F9B93A; }
    .sub-text  { color:#94A8C4; font-size:1rem; line-height:1.7; margin-top:.75rem; }
    .teal-bar  { width:48px; height:3px; background:linear-gradient(90deg,#088A77,#0FD6B8,transparent); border-radius:4px; margin:.75rem 0 1rem; }

    .stat-hero { text-align:center; padding:1.25rem; background:linear-gradient(145deg,#0B1E3A,#071326); border:1px solid rgba(15,214,184,.10); border-radius:12px; position:relative; overflow:hidden; }
    .stat-hero::after { content:''; position:absolute; bottom:0; left:0; right:0; height:2px; background:linear-gradient(90deg,#088A77,#0FD6B8); }
    .stat-hero .num { font-size:2rem; font-weight:800; letter-spacing:-.04em; color:#0FD6B8; }
    .stat-hero .lbl { font-size:.72rem; color:#4A6080; text-transform:uppercase; letter-spacing:.08em; margin-top:4px; }

    .job-card { background:linear-gradient(145deg,#0B1E3A,#071326); border:1px solid rgba(15,214,184,.10); border-radius:12px; padding:1.125rem 1.25rem; margin-bottom:.75rem; border-left:3px solid transparent; transition:border-color .2s; }
    .job-card.urgent { border-left-color: #FF4068; }
    .job-title { font-size:.9375rem; font-weight:700; color:#E4EDF8; margin-bottom:.375rem; }
    .job-meta  { font-size:.8125rem; color:#94A8C4; margin-bottom:.5rem; }

    .course-card { background:linear-gradient(145deg,#0B1E3A,#071326); border:1px solid rgba(15,214,184,.10); border-radius:12px; overflow:hidden; margin-bottom:.75rem; }
    .course-banner { padding:2rem 1rem; text-align:center; font-size:2.5rem; }
    .course-body { padding:1rem 1.25rem 1.25rem; }
    .course-title { font-size:.9375rem; font-weight:700; color:#E4EDF8; margin-bottom:.375rem; }
    .course-desc { font-size:.8125rem; color:#94A8C4; line-height:1.55; margin-bottom:.75rem; }

    .talent-card { background:linear-gradient(145deg,#0B1E3A,#071326); border:1px solid rgba(15,214,184,.10); border-radius:12px; padding:1.25rem; margin-bottom:.75rem; text-align:center; }
    .talent-avatar { width:52px; height:52px; border-radius:50%; display:inline-flex; align-items:center; justify-content:center; font-weight:800; font-size:1.1rem; color:#fff; margin-bottom:.75rem; }
    .talent-name { font-size:.9375rem; font-weight:700; color:#E4EDF8; }
    .talent-spec { font-size:.8125rem; color:#0FD6B8; margin:.25rem 0; }
    .talent-loc  { font-size:.78125rem; color:#94A8C4; margin-bottom:.75rem; }

    .coach-card { background:linear-gradient(145deg,#0B1E3A,#071326); border:1px solid rgba(15,214,184,.10); border-radius:12px; padding:1.125rem; margin-bottom:.75rem; }
    .lic-row { background:#091830; border:1px solid rgba(15,214,184,.10); border-radius:10px; padding:.875rem 1rem; margin-bottom:.5rem; display:flex; align-items:center; gap:.75rem; flex-wrap:wrap; }
    .lic-name { font-size:.9375rem; font-weight:600; color:#E4EDF8; }
    .lic-meta { font-size:.78125rem; color:#94A8C4; margin-top:2px; }

    .notif-item { background:#091830; border:1px solid rgba(15,214,184,.08); border-radius:10px; padding:.875rem 1rem; margin-bottom:.5rem; display:flex; gap:.75rem; align-items:flex-start; }
    .notif-icon { font-size:1.25rem; flex-shrink:0; }
    .notif-title { font-size:.875rem; font-weight:600; color:#E4EDF8; margin-bottom:2px; }
    .notif-desc { font-size:.8125rem; color:#94A8C4; line-height:1.45; }
    .notif-time { font-size:.7rem; color:#4A6080; margin-top:3px; }
    .unread-dot { width:7px; height:7px; background:#0FD6B8; border-radius:50%; flex-shrink:0; margin-top:6px; }

    /* SESSION / BOOKING ROW */
    .session-row { background:#091830; border:1px solid rgba(15,214,184,.10); border-radius:10px; padding:.875rem 1rem; margin-bottom:.5rem; display:flex; align-items:center; gap:.75rem; flex-wrap:wrap; }

    /* CHECKLIST */
    .chk-row { background:#091830; border:1px solid rgba(15,214,184,.10); border-radius:10px; padding:.875rem 1rem; margin-bottom:.5rem; }
    .chk-done { border-color:rgba(34,211,160,.2); background:rgba(34,211,160,.03); }

    /* TELE PLATFORM ROW */
    .tele-row { background:#091830; border:1px solid rgba(15,214,184,.10); border-radius:10px; padding:.875rem 1rem; margin-bottom:.5rem; display:flex; align-items:center; gap:.75rem; flex-wrap:wrap; }
    .tele-name { font-size:.9375rem; font-weight:600; color:#E4EDF8; }
    .tele-region { font-size:.78125rem; color:#94A8C4; margin-top:2px; }

    /* PLAN CARD */
    .plan-card { background:linear-gradient(145deg,#0B1E3A,#071326); border:1px solid rgba(15,214,184,.10); border-radius:14px; padding:1.5rem; margin-bottom:1rem; position:relative; }
    .plan-card.featured { border-color:#088A77; background:linear-gradient(145deg,#0E2445,#0B1E3A); }
    .plan-name { font-family:'JetBrains Mono',monospace; font-size:.68rem; letter-spacing:.14em; text-transform:uppercase; color:#4A6080; margin-bottom:.75rem; }
    .plan-price { font-size:2.25rem; font-weight:800; letter-spacing:-.05em; color:#E4EDF8; }
    .plan-price sup { font-size:1rem; color:#0FD6B8; vertical-align:top; margin-top:.4rem; }
    .plan-per { font-size:.875rem; font-weight:400; color:#4A6080; }
    .plan-feat { font-size:.875rem; color:#94A8C4; padding:.35rem 0; display:flex; align-items:flex-start; gap:.5rem; }
    .plan-feat .ck { color:#0FD6B8; flex-shrink:0; }
    .plan-feat.no .ck { color:#243450; }
    .plan-feat.no span { color:#243450; }

    /* AUTH PAGE */
    .auth-container { max-width:480px; margin:0 auto; padding:2rem; }
    .auth-card { background:linear-gradient(145deg,#0E2445,#0B1E3A); border:1px solid rgba(15,214,184,.22); border-radius:20px; padding:2.5rem; }
    .auth-title { font-size:1.75rem; font-weight:800; letter-spacing:-.035em; margin-bottom:.25rem; }
    .auth-sub { color:#94A8C4; font-size:.875rem; margin-bottom:1.5rem; }

    /* LANDING HERO */
    .landing-hero { padding: 4rem 2rem 2rem; text-align:center; }
    .hero-badge { display:inline-flex; align-items:center; gap:.5rem; background:rgba(15,214,184,.08); border:1px solid rgba(15,214,184,.35); padding:.375rem 1rem; border-radius:100px; font-size:.72rem; font-weight:700; letter-spacing:.1em; text-transform:uppercase; color:#0FD6B8; margin-bottom:1.5rem; }
    .hero-h1 { font-size:3rem; font-weight:800; letter-spacing:-.05em; line-height:1.06; }
    .hero-sub { font-size:1.0625rem; color:#94A8C4; line-height:1.72; max-width:580px; margin:.75rem auto 2rem; }

    /* SIDEBAR LOGO */
    .sidebar-logo { font-size:1.25rem; font-weight:800; letter-spacing:-.025em; color:#E4EDF8; margin-bottom:.25rem; }
    .sidebar-logo span { color:#0FD6B8; }
    .sidebar-plan { background:rgba(15,214,184,.08); border:1px solid rgba(15,214,184,.22); color:#0FD6B8; font-size:.65rem; font-weight:700; letter-spacing:.1em; text-transform:uppercase; padding:3px 10px; border-radius:100px; display:inline-block; margin-top:.5rem; }
    .sidebar-user { font-size:.875rem; color:#94A8C4; }
    .sidebar-name { font-size:.9375rem; font-weight:700; color:#E4EDF8; }

    /* SUCCESS / ERROR banners */
    .success-banner { background:rgba(34,211,160,.08); border:1px solid rgba(34,211,160,.25); border-radius:10px; padding:.875rem 1rem; color:#22D3A0; font-size:.875rem; margin-bottom:1rem; }
    .warning-banner { background:rgba(249,185,58,.08); border:1px solid rgba(249,185,58,.25); border-radius:10px; padding:.875rem 1rem; color:#F9B93A; font-size:.875rem; margin-bottom:1rem; }
    .error-banner   { background:rgba(255,64,104,.08); border:1px solid rgba(255,64,104,.25); border-radius:10px; padding:.875rem 1rem; color:#FF4068; font-size:.875rem; margin-bottom:1rem; }

    /* TOPBAR badges */
    .topbar-wrap { display:flex; align-items:center; justify-content:space-between; padding:.5rem 0 1.5rem; border-bottom:1px solid rgba(15,214,184,.10); margin-bottom:1.5rem; }
    .topbar-title { font-size:1.625rem; font-weight:800; letter-spacing:-.035em; }
    .topbar-desc  { font-size:.875rem; color:#94A8C4; margin-top:2px; }

    /* SETTINGS TOGGLE ROW */
    .setting-row { display:flex; align-items:flex-start; justify-content:space-between; padding:.875rem 0; border-bottom:1px solid rgba(15,214,184,.07); gap:1rem; }
    .setting-label { font-size:.9375rem; font-weight:500; color:#E4EDF8; }
    .setting-desc  { font-size:.8125rem; color:#94A8C4; margin-top:3px; line-height:1.45; }

    /* NUMBER / DATE INPUT */
    input[type=number], input[type=date], input[type=datetime-local], input[type=email], input[type=password], input[type=tel] {
        background: #091830 !important;
        color: #E4EDF8 !important;
        border: 1px solid rgba(15,214,184,.10) !important;
        border-radius: 8px !important;
        font-family: 'Plus Jakarta Sans', sans-serif !important;
    }
    </style>
    """, unsafe_allow_html=True)


# ─── SESSION STATE INIT ────────────────────────────────────────────────
def init_state():
    defaults = {
        "logged_in":       False,
        "user_name":       "",
        "user_email":      "",
        "user_specialty":  "",
        "user_plan":       "Free",
        "active_tab":      "🏠 Dashboard",
        "cme_entries":     [],
        "licenses":        [
            {"id":1,"name":"MCI / NMC Registration","body":"Medical Council of India","country":"🇮🇳 India","num":"MCI-789456","issue":"2020-01-01","expiry":"2026-12-31","status":"valid"},
            {"id":2,"name":"GMC Full Registration","body":"General Medical Council","country":"🇬🇧 United Kingdom","num":"GMC-7654321","issue":"2018-06-01","expiry":str((date.today()+timedelta(days=45))),"status":"expiring"},
        ],
        "notifications":   [
            {"id":1,"title":"🚨 Urgent Job Alert","desc":"Emergency Physician role at AIIMS Delhi — apply before midnight.","time":"5 min ago","col":"crimson","read":False},
            {"id":2,"title":"⚠️ License Expiring","desc":"Your GMC registration expires in 45 days. Renew now.","time":"2 hrs ago","col":"amber","read":False},
            {"id":3,"title":"📊 CME Reminder","desc":"You need 11.5 more credits to meet your MCI annual target.","time":"Yesterday","col":"teal","read":False},
            {"id":4,"title":"🎓 New Course Available","desc":"Advanced POCUS (15 CME credits) is now available.","time":"2 days ago","col":"teal","read":False},
            {"id":5,"title":"👁️ Profile View","desc":"Your profile was viewed by 3 recruiters this week.","time":"3 days ago","col":"purple","read":True},
        ],
        "career_sessions": [],
        "applied_jobs":    [],
        "enrolled_courses":[],
        "readiness_items": {
            "Valid Passport (2+ years)": True,
            "Primary Medical License Active": True,
            "ACLS / BLS Certification": True,
            "Yellow Fever Vaccination": False,
            "International Travel Insurance": False,
            "Tropical Medicine Training": False,
            "ATLS Certification": False,
            "WHO EMT Training": False,
        },
        "notif_prefs": {
            "License Expiry Alerts": True,
            "Emergency Job Alerts": True,
            "CME Deadline Reminders": True,
            "New Course Alerts": False,
            "Telemedicine Bookings": True,
            "Marketing Updates": False,
        },
        "tele_status":   "🟢 Available Now",
        "tele_rate":     "₹1,500",
        "tele_langs":    "English, Hindi",
        "profile_bio":   "",
        "cv_data":       {},
        "ats_score":     None,
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v


# ─── CHART HELPERS ────────────────────────────────────────────────────
CHART_LAYOUT = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(family="Plus Jakarta Sans", color="#94A8C4", size=12),
    margin=dict(l=10, r=10, t=30, b=10),
)

def donut_chart(value, total, title, color="#0FD6B8"):
    pct = min(100, round(value / total * 100))
    fig = go.Figure(go.Pie(
        values=[pct, 100 - pct],
        labels=["Achieved", "Remaining"],
        hole=0.72,
        marker_colors=[color, "#0E2445"],
        textinfo="none",
        sort=False,
        hoverinfo="skip",
    ))
    fig.update_layout(
        **CHART_LAYOUT,
        showlegend=False,
        height=200,
        annotations=[dict(
            text=f"<b>{pct}%</b><br><span style='font-size:11px'>{title}</span>",
            x=0.5, y=0.5, font=dict(size=18, color="#E4EDF8", family="Plus Jakarta Sans"),
            showarrow=False,
        )],
    )
    return fig

def bar_chart(labels, values, colors=None, title=""):
    if not colors:
        colors = ["#0FD6B8"] * len(values)
    fig = go.Figure(go.Bar(
        x=values, y=labels, orientation="h",
        marker_color=colors, text=[f"{v}%" for v in values],
        textposition="outside", textfont=dict(color="#94A8C4", size=11),
    ))
    fig.update_layout(
        **CHART_LAYOUT,
        height=max(140, len(labels) * 44),
        title=dict(text=title, font=dict(size=13, color="#94A8C4")),
        xaxis=dict(range=[0, 115], showgrid=False, visible=False),
        yaxis=dict(showgrid=False, tickfont=dict(size=12, color="#94A8C4")),
    )
    return fig

def gauge_chart(value, title="Score"):
    color = "#22D3A0" if value >= 80 else "#0FD6B8" if value >= 50 else "#F9B93A"
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=value,
        title={"text": title, "font": {"size": 13, "color": "#94A8C4"}},
        number={"suffix": "%", "font": {"size": 32, "color": color, "family": "Plus Jakarta Sans"}},
        gauge={
            "axis": {"range": [0, 100], "tickfont": {"size": 10, "color": "#4A6080"}, "tickcolor": "#4A6080"},
            "bar": {"color": color, "thickness": 0.28},
            "bgcolor": "#0E2445",
            "borderwidth": 0,
            "steps": [
                {"range": [0, 50],  "color": "#071326"},
                {"range": [50, 80], "color": "#091830"},
                {"range": [80,100], "color": "#0B1E3A"},
            ],
        },
    ))
    fig.update_layout(**CHART_LAYOUT, height=220)
    return fig

def line_chart(x, y, title="", color="#0FD6B8"):
    fig = go.Figure(go.Scatter(
        x=x, y=y, mode="lines+markers",
        line=dict(color=color, width=2.5),
        marker=dict(size=6, color=color),
        fill="tozeroy",
        fillcolor=f"rgba(15,214,184,0.06)",
    ))
    fig.update_layout(
        **CHART_LAYOUT, height=200,
        title=dict(text=title, font=dict(size=13, color="#94A8C4")),
        xaxis=dict(showgrid=False, tickfont=dict(size=10, color="#4A6080")),
        yaxis=dict(showgrid=True, gridcolor="rgba(15,214,184,.07)", tickfont=dict(size=10, color="#4A6080")),
    )
    return fig


# ─── REUSABLE HTML COMPONENTS ─────────────────────────────────────────
def card(title, content, border_color="#0FD6B8"):
    bc = f"rgba({{'teal':'15,214,184','amber':'249,185,58','crimson':'255,64,104','green':'34,211,160'}}.get(border_color,'15,214,184'),.22)"
    return f"""
    <div class="med-card">
        <span class="med-card-title">{title}</span>
        {content}
    </div>"""

def topbar(title, desc=""):
    st.markdown(f"""
    <div class="topbar-wrap">
      <div>
        <div class="topbar-title">{title}</div>
        <div class="topbar-desc">{desc}</div>
      </div>
    </div>""", unsafe_allow_html=True)

def stat_row(stats):
    """stats = list of (value, label, color) tuples"""
    cols = st.columns(len(stats))
    for col, (val, lbl, clr) in zip(cols, stats):
        with col:
            st.markdown(f"""
            <div class="stat-hero">
              <div class="num" style="color:{clr}">{val}</div>
              <div class="lbl">{lbl}</div>
            </div>""", unsafe_allow_html=True)


# ─── DATA ─────────────────────────────────────────────────────────────
JOBS_DATA = [
    {"emoji":"🏥","title":"Emergency Physician — AIIMS New Delhi","location":"New Delhi, India","pay":"₹2.8L/mo","type":"Urgent","specialty":"Emergency Medicine","urgent":True,"tags":["Full-Time","Government"]},
    {"emoji":"🌍","title":"Mission Physician — MSF Sudan","location":"Khartoum, Sudan","pay":"Stipend + Allowance","type":"Humanitarian","specialty":"General Medicine","urgent":True,"tags":["Deployment","MSF"]},
    {"emoji":"🏨","title":"Locum ICU Consultant — NHS London","location":"London, UK","pay":"£120/hr","type":"Locum","specialty":"Critical Care","urgent":True,"tags":["Locum","NHS"]},
    {"emoji":"📡","title":"Telemedicine Cardiologist — Remote UK","location":"Remote (UK/EU)","pay":"£180/hr","type":"Remote","specialty":"Cardiology","urgent":False,"tags":["Remote","Part-Time"]},
    {"emoji":"🇦🇪","title":"Specialist Surgeon — Dubai Health Authority","location":"Dubai, UAE","pay":"AED 65K/mo","type":"Permanent","specialty":"Surgery","urgent":True,"tags":["Permanent","Tax-Free"]},
    {"emoji":"🇦🇺","title":"Rural GP — Queensland Health","location":"Regional QLD, Australia","pay":"AU$240K/yr","type":"Urgent","specialty":"General Practice","urgent":False,"tags":["Permanent","Rural"]},
    {"emoji":"🔴","title":"IFRC Disaster Nurse — Haiti","location":"Haiti","pay":"Volunteer + Allowance","type":"Emergency","specialty":"Nursing","urgent":True,"tags":["Deployment","IFRC"]},
    {"emoji":"🏥","title":"Anaesthesiologist — Aga Khan Hospital","location":"Nairobi, Kenya","pay":"KES 900K/mo","type":"Permanent","specialty":"Anaesthesiology","urgent":False,"tags":["Permanent","Africa"]},
    {"emoji":"🇸🇬","title":"Consultant Psychiatrist — IMH Singapore","location":"Singapore","pay":"SGD 25K/mo","type":"Permanent","specialty":"Psychiatry","urgent":False,"tags":["Permanent","Asia"]},
    {"emoji":"🇨🇦","title":"Hospitalist Physician — Toronto","location":"Toronto, Canada","pay":"CA$280K/yr","type":"Permanent","specialty":"Internal Medicine","urgent":False,"tags":["Permanent","Canada"]},
]

COURSES_DATA = [
    {"emoji":"❤️","bg":"#041618","title":"Advanced Cardiac Life Support (ACLS)","desc":"ACGME-accredited ACLS recertification with simulation-based modules and written assessment.","credits":8,"duration":"8 hrs","board":"ACGME","price":"Free","category":"Cardiology"},
    {"emoji":"🧠","bg":"#060618","title":"Neurological Emergency Management","desc":"Evidence-based approach to stroke, seizures, meningitis, and altered consciousness in the ED.","credits":6,"duration":"6 hrs","board":"MCI","price":"₹1,200","category":"Neurology"},
    {"emoji":"🫁","bg":"#040e10","title":"Critical Care Ventilation","desc":"Advanced ICU ventilator management for ARDS, COPD, and complex respiratory failure.","credits":12,"duration":"2 days","board":"GMC","price":"£80","category":"Critical Care"},
    {"emoji":"🔬","bg":"#0a040e","title":"Good Clinical Practice (GCP)","desc":"ICH-GCP certification for investigators involved in clinical trials and research.","credits":10,"duration":"10 hrs","board":"WHO","price":"Free","category":"Research"},
    {"emoji":"🩺","bg":"#0e0c04","title":"Point-of-Care Ultrasound (POCUS)","desc":"Hands-on ultrasound for emergency medicine, cardiac, lung, and abdominal assessment.","credits":15,"duration":"3 days","board":"AMC","price":"AU$320","category":"Emergency"},
    {"emoji":"🧬","bg":"#040c18","title":"Precision Medicine in Oncology","desc":"Genomics-driven cancer treatment, biomarkers, and personalised therapy protocols.","credits":8,"duration":"8 hrs","board":"RCPSC","price":"CA$150","category":"Oncology"},
    {"emoji":"🩸","bg":"#180408","title":"Blood Transfusion & Haematology","desc":"Clinical decision-making in transfusion medicine, coagulopathy, and haematological emergencies.","credits":5,"duration":"5 hrs","board":"MCI","price":"₹800","category":"Haematology"},
    {"emoji":"👶","bg":"#041018","title":"Neonatal Resuscitation Programme","desc":"NRP seventh edition — skills for newborn resuscitation in delivery room and NICU.","credits":8,"duration":"8 hrs","board":"ACGME","price":"$120","category":"Paediatrics"},
    {"emoji":"🧘","bg":"#060c04","title":"Mental Health First Aid","desc":"Practical skills to identify, approach, and support individuals with mental health crises.","credits":6,"duration":"6 hrs","board":"GMC","price":"£60","category":"Psychiatry"},
]

TALENT_DATA = [
    {"init":"RA","bg":"#142638","name":"Dr. Rajesh Arora","spec":"Interventional Cardiologist","loc":"Mumbai, India","exp":"15 yrs","tags":["PTCA","Echo","Research"],"avail":True},
    {"init":"SF","bg":"#14281e","name":"Dr. Sadia Farouk","spec":"Emergency Physician","loc":"London, UK","exp":"9 yrs","tags":["ATLS","ACLS","Trauma"],"avail":True},
    {"init":"JO","bg":"#281428","name":"Dr. James Osei","spec":"Paediatric Surgeon","loc":"Accra, Ghana","exp":"12 yrs","tags":["Neonatal","Laparoscopy"],"avail":False},
    {"init":"AK","bg":"#221808","name":"Dr. Aisha Karim","spec":"Anaesthesiologist","loc":"Dubai, UAE","exp":"8 yrs","tags":["Regional","Cardiac Anaes"],"avail":True},
    {"init":"PV","bg":"#10142a","name":"Dr. Priya Venkat","spec":"Neurologist","loc":"Chennai, India","exp":"11 yrs","tags":["Epilepsy","Stroke","EEG"],"avail":True},
    {"init":"MH","bg":"#0c1c28","name":"Dr. Mohammed Hassan","spec":"Radiologist","loc":"Riyadh, KSA","exp":"14 yrs","tags":["MRI","CT","Intervention"],"avail":False},
    {"init":"LT","bg":"#041e1c","name":"Nurse Lucy Tang","spec":"ICU / Critical Care RN","loc":"Sydney, Australia","exp":"7 yrs","tags":["ICU","Ventilator","CVVH"],"avail":True},
    {"init":"BR","bg":"#1e0812","name":"Dr. Beatriz Ramos","spec":"Oncologist","loc":"São Paulo, Brazil","exp":"10 yrs","tags":["Chemotherapy","Breast","Research"],"avail":False},
    {"init":"KS","bg":"#041428","name":"Dr. Kwame Sarpong","spec":"Infectious Disease","loc":"Accra, Ghana","exp":"8 yrs","tags":["HIV","Malaria","TB"],"avail":True},
    {"init":"YL","bg":"#181408","name":"Dr. Yuki Lee","spec":"Psychiatrist","loc":"Tokyo, Japan","exp":"6 yrs","tags":["CBT","Mood Disorders"],"avail":True},
    {"init":"AR","bg":"#0a1428","name":"Dr. Ananya Roy","spec":"Obstetrician & Gynaecologist","loc":"Kolkata, India","exp":"13 yrs","tags":["High-Risk OB","Laparoscopy"],"avail":True},
    {"init":"FM","bg":"#140a28","name":"Dr. Felipe Moura","spec":"Cardiologist","loc":"São Paulo, Brazil","exp":"10 yrs","tags":["Echo","Cardiac MRI"],"avail":False},
]

COACHES_DATA = [
    {"init":"MP","bg":"linear-gradient(135deg,#0c2c1c,#0BB89D)","name":"Dr. Meera Pillai","spec":"Healthcare Strategy","exp":"15 yrs","rating":"4.9","sessions":340,"price":"₹3,500/hr"},
    {"init":"JO","bg":"linear-gradient(135deg,#0a1c48,#4B8EF5)","name":"Prof. James Osei","spec":"NHS Career Pathways","exp":"20 yrs","rating":"4.8","sessions":520,"price":"£150/hr"},
    {"init":"FR","bg":"linear-gradient(135deg,#280a18,#A078F8)","name":"Dr. Fatima Al-Rashid","spec":"Middle East Medical","exp":"12 yrs","rating":"4.9","sessions":210,"price":"AED 800/hr"},
    {"init":"KR","bg":"linear-gradient(135deg,#281000,#F9B93A)","name":"Mr. Kiran Rao","spec":"Medical Recruitment","exp":"18 yrs","rating":"4.7","sessions":680,"price":"₹2,800/hr"},
    {"init":"SB","bg":"linear-gradient(135deg,#0a2020,#22D3A0)","name":"Dr. Sarah Benson","spec":"Emergency Medicine Careers","exp":"14 yrs","rating":"4.8","sessions":290,"price":"$200/hr"},
    {"init":"RV","bg":"linear-gradient(135deg,#180828,#A078F8)","name":"Dr. Ravi Verma","spec":"IMGs & International Transitions","exp":"10 yrs","rating":"4.9","sessions":415,"price":"₹4,000/hr"},
]

TELE_PLATFORMS = [
    {"emoji":"🩺","name":"Practo","region":"India · South Asia","status":"green","sessions":18,"earn":"₹27K"},
    {"emoji":"📱","name":"Tata Health","region":"India · National","status":"green","sessions":12,"earn":"₹18K"},
    {"emoji":"💻","name":"Teladoc Health","region":"USA · Global","status":"amber","sessions":5,"earn":"$950"},
    {"emoji":"🌐","name":"Babylon Health","region":"UK · Africa","status":"red","sessions":0,"earn":"£0"},
    {"emoji":"🏥","name":"DoctorOnDemand","region":"USA","status":"green","sessions":3,"earn":"$540"},
    {"emoji":"🩺","name":"Apollo 24|7","region":"India · Tier 2 cities","status":"amber","sessions":8,"earn":"₹12K"},
]

PLANS = {
    "Free":         {"price":"₹0","per":"forever","color":"#4A6080"},
    "Professional": {"price":"₹299","per":"/month","color":"#0FD6B8"},
    "Growth":       {"price":"₹799","per":"/month","color":"#F9B93A"},
    "Elite":        {"price":"₹1,499","per":"/month","color":"#A078F8"},
}

PLAN_FEATURES = {
    "Free":         ["1 ATS Check / month","1 CV Template","Basic CME Tracker","Browse Job Board"],
    "Professional": ["Unlimited ATS Checks","20+ CV Templates","Full CME Tracker + Reports","License Tracker (5)","3 Mock Interviews/month","1 Career Advisory/month"],
    "Growth":       ["Everything in Professional","Unlimited Mock Interviews","4 Advisory Sessions/month","Unlimited Licenses","Telemedicine Listings","Priority Job Alerts"],
    "Elite":        ["Everything in Growth","Dedicated Career Coach","Weekly 1-on-1 Check-ins","Headhunter Network","Executive CV Strategy","Managed Job Applications"],
}


# ═══════════════════════════════════════════════════════════════════════
#  PAGES
# ═══════════════════════════════════════════════════════════════════════

# ─── LANDING PAGE ─────────────────────────────────────────────────────
def page_landing():
    st.markdown("""
    <div class="landing-hero">
      <div class="hero-badge">⚕️ The World's #1 Healthcare Career Network</div>
      <div class="hero-h1">Your Global <span class="serif-em">Healthcare</span><br>
        <span style="color:#0FD6B8">Career Hub</span></div>
      <div class="hero-sub">
        CME tracking, ATS-ready CVs, license management, emergency deployments,
        and telemedicine connections — everything a healthcare professional needs,
        unified in one powerful platform.
      </div>
    </div>""", unsafe_allow_html=True)

    # Stats row
    c1,c2,c3,c4,c5 = st.columns(5)
    for col, (val, lbl, clr) in zip(
        [c1,c2,c3,c4,c5],
        [("148K+","Professionals","#0FD6B8"),("94","Countries","#0FD6B8"),
         ("12,400+","Live Jobs","#F9B93A"),("2,800+","CME Courses","#0FD6B8"),("340","Emergency Deploy","#FF4068")]
    ):
        with col:
            st.markdown(f'<div class="stat-hero"><div class="num" style="color:{clr}">{val}</div><div class="lbl">{lbl}</div></div>',unsafe_allow_html=True)

    st.markdown("<br>",unsafe_allow_html=True)

    # CTA buttons
    col1, col2, col3 = st.columns([2,1,2])
    with col2:
        if st.button("🚀  Get Started Free", key="land_cta", use_container_width=True):
            st.session_state.active_tab = "__register__"
            st.rerun()

    st.markdown("<br><br>",unsafe_allow_html=True)

    # Modules preview
    st.markdown("""
    <div style="text-align:center;margin-bottom:2.5rem">
      <span class="eyebrow">// Platform Modules</span>
      <div class="big-title">Nine Powerful Tools.<br><span class="serif-em">One Platform.</span></div>
      <div class="teal-bar" style="margin:1rem auto;"></div>
      <div class="sub-text" style="max-width:560px;margin:0 auto">
        Built exclusively for healthcare professionals — from junior doctors to senior consultants,
        across every specialty and every continent.
      </div>
    </div>""",unsafe_allow_html=True)

    modules = [
        ("📊","CME Tracker","Track CME credits across 40+ accrediting boards globally. Auto-compliance reports.","Auto-Compliance"),
        ("📄","ATS CV Builder","ATS-optimised medical CV with 20+ specialty-specific templates. Live ATS scoring.","AI-Powered"),
        ("🪪","License Tracker","Manage medical licenses across countries. Smart renewal alerts.","Multi-Country"),
        ("🚨","Emergency Job Board","Urgent vacancies, disaster response, locum cover. 340+ live deployments.","🔴 340 Live"),
        ("🎖️","Deployment Readiness","Build your rapid deployment profile for WHO, MSF, IFRC missions.","WHO/MSF Ready"),
        ("🎓","Training & Courses","2,800+ accredited online CME courses from top medical institutions.","2,800+ Courses"),
        ("📡","Telemedicine Network","Multi-platform availability management and remote practice licensing.","Global Network"),
        ("🏥","Healthcare Talent Pool","Explore 148,000+ verified healthcare professionals worldwide.","148K+ Profiles"),
        ("🧭","Career Services","1-on-1 advisory, mock interviews, salary benchmarking, career roadmaps.","Expert Coaches"),
    ]

    cols_row1 = st.columns(3)
    cols_row2 = st.columns(3)
    cols_row3 = st.columns(3)
    all_col_rows = [cols_row1, cols_row2, cols_row3]

    for i, (emoji, title, desc, tag) in enumerate(modules):
        row = i // 3
        col_idx = i % 3
        tag_class = "pill-red" if "🔴" in tag else "pill-teal"
        with all_col_rows[row][col_idx]:
            st.markdown(f"""
            <div class="med-card" style="min-height:180px;cursor:pointer">
              <div style="display:flex;align-items:center;gap:.5rem;margin-bottom:.75rem">
                <span style="font-size:1.75rem">{emoji}</span>
                <span style="font-size:.65rem;color:#4A6080;font-family:'JetBrains Mono',monospace">0{i+1}</span>
              </div>
              <div style="font-size:.9375rem;font-weight:700;color:#E4EDF8;margin-bottom:.5rem">{title}</div>
              <div style="font-size:.8125rem;color:#94A8C4;line-height:1.6;margin-bottom:.75rem">{desc}</div>
              <span class="{tag_class}">{tag}</span>
            </div>""",unsafe_allow_html=True)

    st.markdown("<br>",unsafe_allow_html=True)

    # Auth section
    st.markdown('<div style="text-align:center"><span class="eyebrow">// Get Started Today</span></div>',unsafe_allow_html=True)
    st.markdown("<br>",unsafe_allow_html=True)
    c1,c2,c3 = st.columns([1,2,1])
    with c2:
        tab_login, tab_register = st.tabs(["Sign In", "Create Account"])
        with tab_login:
            page_login_inline()
        with tab_register:
            page_register_inline()


# ─── AUTH INLINE ──────────────────────────────────────────────────────
def page_login_inline():
    with st.form("form_login"):
        st.markdown('<div class="auth-sub" style="margin-bottom:1rem">Welcome back to MedGlobal</div>',unsafe_allow_html=True)
        email = st.text_input("Email Address", placeholder="you@hospital.org", key="li_em")
        pw    = st.text_input("Password", type="password", placeholder="••••••••", key="li_pw")
        submitted = st.form_submit_button("Sign In →", use_container_width=True)
        if submitted:
            if email:
                name = email.split("@")[0].replace("."," ").title()
                st.session_state.logged_in    = True
                st.session_state.user_name    = f"Dr. {name}"
                st.session_state.user_email   = email
                st.session_state.user_specialty = "Cardiology"
                st.session_state.active_tab   = "🏠 Dashboard"
                st.success("Welcome back! Redirecting…")
                time.sleep(0.6)
                st.rerun()
            else:
                st.error("Please enter your email address.")


def page_register_inline():
    with st.form("form_register"):
        st.markdown('<div class="auth-sub" style="margin-bottom:1rem">Free forever. No credit card required.</div>',unsafe_allow_html=True)
        c1, c2 = st.columns(2)
        with c1: fname = st.text_input("First Name", placeholder="Dr. Sarah", key="su_fn")
        with c2: lname = st.text_input("Last Name",  placeholder="Ahmed",     key="su_ln")
        email  = st.text_input("Email Address", placeholder="sarah@hospital.org", key="su_em")
        spec   = st.selectbox("Primary Specialty", [
            "Select your specialty…","Internal Medicine","Surgery — General","Surgery — Cardiothoracic",
            "Emergency Medicine","Anaesthesiology","Paediatrics","Obstetrics & Gynaecology",
            "Psychiatry","Radiology","Pathology","Oncology","Neurology","Cardiology",
            "Nursing — ICU","Nursing — General","Allied Health","Public Health",
        ], key="su_sp")
        pw = st.text_input("Password", type="password", placeholder="Min 8 characters", key="su_pw")
        terms = st.checkbox("I agree to the Terms of Service and Privacy Policy")
        submitted = st.form_submit_button("Create My Account →", use_container_width=True)
        if submitted:
            if not fname or not email or spec == "Select your specialty…":
                st.error("Please fill in all required fields.")
            elif not terms:
                st.warning("Please agree to the Terms of Service.")
            else:
                st.session_state.logged_in     = True
                st.session_state.user_name     = f"{fname} {lname}".strip()
                st.session_state.user_email    = email
                st.session_state.user_specialty= spec
                st.session_state.active_tab    = "🏠 Dashboard"
                st.success("🎉 Account created! Welcome to MedGlobal.")
                time.sleep(0.8)
                st.rerun()


# ─── SIDEBAR ──────────────────────────────────────────────────────────
SIDEBAR_SECTIONS = {
    "Overview":     ["🏠 Dashboard"],
    "Clinical":     ["📊 CME Tracker","📄 ATS CV Builder","🪪 License Tracker"],
    "Opportunities":["🚨 Emergency Jobs","🎖️ Deployment Readiness"],
    "Growth":       ["🎓 Training & Courses","📡 Telemedicine","🏥 Talent Pool","🧭 Career Services"],
    "Account":      ["⚙️ Settings","🔔 Notifications"],
}

def render_sidebar():
    with st.sidebar:
        # Logo & User
        plan_color = {"Free":"#4A6080","Professional":"#0FD6B8","Growth":"#F9B93A","Elite":"#A078F8"}.get(st.session_state.user_plan,"#4A6080")
        st.markdown(f"""
        <div style="padding:.5rem 0 1rem">
          <div class="sidebar-logo">Med<span>Global</span></div>
          <div class="sidebar-name">{st.session_state.user_name}</div>
          <div class="sidebar-user">{st.session_state.user_specialty}</div>
          <div class="sidebar-plan" style="border-color:{plan_color};color:{plan_color}">
            ⭐ {st.session_state.user_plan} Plan
          </div>
        </div>""",unsafe_allow_html=True)

        unread = sum(1 for n in st.session_state.notifications if not n["read"])

        # Navigation
        all_tabs = []
        for section, tabs in SIDEBAR_SECTIONS.items():
            st.markdown(f'<div style="font-family:\'JetBrains Mono\',monospace;font-size:.6rem;letter-spacing:.18em;text-transform:uppercase;color:#243450;padding:.75rem .75rem .25rem;margin-top:.25rem">{section}</div>',unsafe_allow_html=True)
            for tab in tabs:
                is_active = st.session_state.active_tab == tab
                badge = f' 🔴' if tab=="🔔 Notifications" and unread>0 else ""
                badge_jobs = " ⚡" if tab=="🚨 Emergency Jobs" else ""
                btn_style = "background:rgba(15,214,184,.08);color:#0FD6B8;border:1px solid rgba(15,214,184,.18);" if is_active else ""
                if st.button(f"{tab}{badge}{badge_jobs}", key=f"nav_{tab}", use_container_width=True):
                    st.session_state.active_tab = tab
                    st.rerun()

        st.divider()
        # Upgrade prompt if Free
        if st.session_state.user_plan == "Free":
            st.markdown('<div style="background:rgba(15,214,184,.06);border:1px solid rgba(15,214,184,.15);border-radius:10px;padding:.875rem;margin:.5rem 0"><div style="font-size:.875rem;font-weight:700;color:#E4EDF8;margin-bottom:.25rem">🔓 Unlock Full Access</div><div style="font-size:.75rem;color:#94A8C4;line-height:1.5;margin-bottom:.75rem">Upgrade to Professional for unlimited tools.</div></div>',unsafe_allow_html=True)
            if st.button("⬆ Upgrade Plan", use_container_width=True, key="sidebar_upgrade"):
                st.session_state.active_tab = "⚙️ Settings"
                st.rerun()

        if st.button("← Sign Out", use_container_width=True, key="signout"):
            for key in list(st.session_state.keys()):
                del st.session_state[key]
            st.rerun()


# ─── DASHBOARD HOME ────────────────────────────────────────────────────
def page_home():
    hour = datetime.now().hour
    greeting = "Good morning" if hour < 12 else "Good afternoon" if hour < 17 else "Good evening"
    short = st.session_state.user_name.replace("Dr. ","").split()[0]

    topbar(f"{greeting}, {st.session_state.user_name} 👋",
           f"Your career overview — {date.today().strftime('%A, %d %B %Y')}")

    # Key metrics
    cme_total = sum(e["credits"] for e in st.session_state.cme_entries)
    unread    = sum(1 for n in st.session_state.notifications if not n["read"])
    done_rdy  = sum(1 for v in st.session_state.readiness_items.values() if v)
    rdy_pct   = round(done_rdy / len(st.session_state.readiness_items) * 100)
    lic_exp   = sum(1 for l in st.session_state.licenses if l["status"]=="expiring")

    c1,c2,c3,c4 = st.columns(4)
    c1.metric("CME Credits (YTD)", f"{cme_total:.1f}", "↑ 0 this month" if not st.session_state.cme_entries else f"↑ {st.session_state.cme_entries[-1]['credits']} last logged")
    c2.metric("Licenses Expiring", str(lic_exp), "⚠ Next 60 days")
    c3.metric("Urgent Jobs", "12", "🔴 New today")
    c4.metric("Readiness Score", f"{rdy_pct}%", f"{done_rdy}/{len(st.session_state.readiness_items)} items done")

    st.markdown("<br>",unsafe_allow_html=True)

    col_left, col_right = st.columns(2)

    with col_left:
        st.markdown("#### 📊 Annual CME Progress")
        st.plotly_chart(donut_chart(cme_total, 30, "Annual Goal"), use_container_width=True, key="home_donut")

        st.markdown("#### ⚡ Quick Actions")
        qc1, qc2 = st.columns(2)
        with qc1:
            if st.button("📊 Log CME Session", use_container_width=True, key="qa_cme"):
                st.session_state.active_tab = "📊 CME Tracker"; st.rerun()
            if st.button("📄 Update My CV", use_container_width=True, key="qa_cv"):
                st.session_state.active_tab = "📄 ATS CV Builder"; st.rerun()
        with qc2:
            if st.button("🚨 View Urgent Jobs", use_container_width=True, key="qa_jobs"):
                st.session_state.active_tab = "🚨 Emergency Jobs"; st.rerun()
            if st.button("🎖️ Readiness Profile", use_container_width=True, key="qa_rdy"):
                st.session_state.active_tab = "🎖️ Deployment Readiness"; st.rerun()

    with col_right:
        st.markdown("#### 🚨 Urgent Vacancies Near You")
        for job in JOBS_DATA[:3]:
            if job["urgent"]:
                tag_html = "".join(f'<span class="pill-red">{t}</span>' for t in job["tags"][:1])
                st.markdown(f"""
                <div class="job-card urgent">
                  <span style="font-size:1.375rem">{job["emoji"]}</span>
                  <div>
                    <div class="job-title">{job["title"]}</div>
                    <div class="job-meta">📍 {job["location"]} &nbsp;|&nbsp; 💰 {job["pay"]}</div>
                    {tag_html}
                    <span class="pill-red">Urgent</span>
                  </div>
                </div>""",unsafe_allow_html=True)

        st.markdown("#### ⚠️ License Alerts")
        for lic in st.session_state.licenses:
            if lic["status"] == "expiring":
                exp = datetime.strptime(lic["expiry"],"%Y-%m-%d")
                days_left = (exp.date()-date.today()).days
                st.markdown(f"""
                <div class="warning-banner">
                  {lic["country"]} &nbsp;<strong>{lic["name"]}</strong>
                  &nbsp;&nbsp;—&nbsp;&nbsp; Expires in <strong>{days_left} days</strong>
                </div>""",unsafe_allow_html=True)

        if unread > 0:
            st.markdown(f"#### 🔔 {unread} Unread Notifications")
            for n in [x for x in st.session_state.notifications if not x["read"]][:2]:
                col_map = {"teal":"pill-teal","amber":"pill-amber","crimson":"pill-red","purple":"pill-purple","blue":"pill-blue"}
                cls = col_map.get(n["col"],"pill-teal")
                st.markdown(f"""
                <div class="notif-item">
                  <div class="notif-icon">{n['title'].split()[0]}</div>
                  <div>
                    <div class="notif-title">{n['title']}</div>
                    <div class="notif-desc">{n['desc']}</div>
                    <div class="notif-time">{n['time']}</div>
                  </div>
                  <span class="{cls}">New</span>
                </div>""",unsafe_allow_html=True)


# ─── CME TRACKER ──────────────────────────────────────────────────────
def page_cme():
    topbar("📊 CME Tracker","Log, monitor, and report your Continuing Medical Education credits across all accrediting bodies.")

    col_form, col_stats = st.columns([1.2, 1])

    with col_form:
        with st.form("cme_form"):
            st.markdown('<span class="med-card-title">Log a New Session</span>',unsafe_allow_html=True)
            title_val = st.text_input("Session / Activity Title", placeholder="e.g. Advanced Cardiac Life Support — AIIMS")
            c1,c2 = st.columns(2)
            with c1: credits_val = st.number_input("Credits Earned", min_value=0.5, max_value=50.0, value=2.0, step=0.5)
            with c2: date_val = st.date_input("Date Completed", value=date.today())
            c3,c4 = st.columns(2)
            with c3:
                board = st.selectbox("Accrediting Board", ["MCI / NMC (India)","GMC (UK)","ACGME (USA)","RCPSC (Canada)","AMC (Australia)","WHO / Global","Internal / Hospital"])
            with c4:
                category = st.selectbox("Category", ["Clinical Competence","Research","Ethics & Law","Teaching","Management","Self-Learning"])
            notes = st.text_area("Certificate / Notes (optional)", placeholder="Certificate number, provider name, or notes…", height=68)
            submitted = st.form_submit_button("+ Log Session", use_container_width=True)
            if submitted:
                if title_val and credits_val:
                    st.session_state.cme_entries.append({
                        "id": len(st.session_state.cme_entries)+1,
                        "title": title_val, "credits": float(credits_val),
                        "date": str(date_val), "board": board, "category": category, "notes": notes
                    })
                    st.session_state.notifications.insert(0,{
                        "id": len(st.session_state.notifications)+1,
                        "title": f"📊 CME Logged: {credits_val} credits",
                        "desc": f'"{title_val[:40]}" successfully logged.',
                        "time": "Just now", "col": "teal", "read": False
                    })
                    st.success(f"✓ {credits_val} CME credits logged successfully!")
                    st.rerun()
                else:
                    st.error("Please fill in the title and credits.")

        # Credit Log
        st.markdown("#### Credit Log")
        if not st.session_state.cme_entries:
            st.markdown('<div style="color:#4A6080;font-size:.875rem;padding:.75rem 0">No sessions logged yet. Add your first entry above.</div>',unsafe_allow_html=True)
        else:
            df = pd.DataFrame(st.session_state.cme_entries)
            # Delete buttons
            for i, entry in enumerate(st.session_state.cme_entries):
                c1,c2,c3,c4,c5 = st.columns([3,1,2,2,0.6])
                with c1: st.markdown(f'<div style="font-size:.875rem;font-weight:500;color:#E4EDF8;padding-top:.5rem">{entry["title"][:35]}</div>',unsafe_allow_html=True)
                with c2: st.markdown(f'<span class="pill-teal">{entry["credits"]}cr</span>',unsafe_allow_html=True)
                with c3: st.markdown(f'<div style="font-size:.78rem;color:#94A8C4;padding-top:.5rem">{entry["board"][:18]}</div>',unsafe_allow_html=True)
                with c4: st.markdown(f'<div style="font-size:.78rem;color:#94A8C4;padding-top:.5rem">{entry["date"]}</div>',unsafe_allow_html=True)
                with c5:
                    if st.button("✕", key=f"del_cme_{entry['id']}", help="Delete"):
                        st.session_state.cme_entries.pop(i)
                        st.rerun()
                st.markdown('<hr style="margin:.25rem 0;border-color:rgba(15,214,184,.06)">',unsafe_allow_html=True)

    with col_stats:
        total = sum(e["credits"] for e in st.session_state.cme_entries)
        st.markdown("#### Annual Progress")
        st.plotly_chart(donut_chart(total, 30, "Annual Goal"), use_container_width=True, key="cme_donut")
        st.markdown(f'<div style="text-align:center;font-size:1.625rem;font-weight:800;color:#0FD6B8;letter-spacing:-.04em;margin-bottom:.5rem">{total:.1f} <span style="font-size:.9375rem;font-weight:400;color:#94A8C4">/ 30 credits</span></div>',unsafe_allow_html=True)

        # Progress by board
        board_totals = {}
        for e in st.session_state.cme_entries:
            board_totals[e["board"]] = board_totals.get(e["board"],0) + e["credits"]

        st.markdown("#### Progress by Board")
        boards_config = [
            ("MCI / NMC (India)", 30, "#0FD6B8"),
            ("GMC (UK)", 50, "#F9B93A"),
            ("ACGME (USA)", 20, "#22D3A0"),
            ("AMC (Australia)", 30, "#4B8EF5"),
        ]
        for bname, btarget, bcol in boards_config:
            bval = board_totals.get(bname, 0)
            pct = min(100, round(bval/btarget*100))
            st.markdown(f"""
            <div style="display:flex;justify-content:space-between;font-size:.8125rem;color:#94A8C4;margin-bottom:4px">
              <span>{bname}</span><span style="color:{bcol};font-weight:600">{bval}/{btarget} cr</span>
            </div>""",unsafe_allow_html=True)
            st.progress(pct/100)
            st.markdown("<div style='margin-bottom:.5rem'></div>",unsafe_allow_html=True)

        st.markdown("#### Compliance Boards")
        boards_info = [
            ("🇮🇳","MCI / NMC","30 credits / year","pill-amber"),
            ("🇬🇧","GMC (UK)","250 credits / 5 years","pill-teal"),
            ("🇺🇸","ACGME","20 credits / year","pill-blue"),
            ("🇦🇺","AMC","150 credits / 3 years","pill-green"),
        ]
        for flag,brd,req,cls in boards_info:
            st.markdown(f"""
            <div style="display:flex;justify-content:space-between;align-items:center;padding:.625rem .875rem;background:#091830;border-radius:8px;margin-bottom:.375rem">
              <span style="font-size:.875rem">{flag} {brd}</span>
              <span class="{cls}">{req}</span>
            </div>""",unsafe_allow_html=True)


# ─── ATS CV BUILDER ────────────────────────────────────────────────────
def page_cv():
    topbar("📄 ATS CV Builder","Build a healthcare-optimised, ATS-friendly CV. Live preview with instant ATS scoring.")

    tab_build, tab_preview, tab_score = st.tabs(["✏️ Build Your CV","👁️ Preview","🎯 ATS Score"])

    with tab_build:
        c1, c2 = st.columns(2)
        with c1:
            with st.form("cv_form_personal"):
                st.markdown('<span class="med-card-title">Personal Details</span>',unsafe_allow_html=True)
                cv_name = st.text_input("Full Name & Title", value=st.session_state.cv_data.get("name",""), placeholder="Dr. Sarah Ahmed")
                cv_spec = st.text_input("Professional Title / Specialty", value=st.session_state.cv_data.get("spec",""), placeholder="Interventional Cardiologist")
                cv_email= st.text_input("Email", value=st.session_state.cv_data.get("email",""), placeholder="sarah@hospital.org")
                cv_phone= st.text_input("Phone", value=st.session_state.cv_data.get("phone",""), placeholder="+91 98765 43210")
                cv_loc  = st.text_input("Location", value=st.session_state.cv_data.get("location",""), placeholder="New Delhi, India (Open to Relocation)")
                cv_quals= st.text_input("Degrees & Qualifications", value=st.session_state.cv_data.get("quals",""), placeholder="MBBS (AIIMS), MD, DM, FRCP")
                cv_skills=st.text_input("Core Skills (comma separated)", value=st.session_state.cv_data.get("skills",""), placeholder="PTCA, Echocardiography, ACLS, Research, Leadership")
                saved = st.form_submit_button("Save Details", use_container_width=True)
                if saved:
                    st.session_state.cv_data.update({"name":cv_name,"spec":cv_spec,"email":cv_email,"phone":cv_phone,"location":cv_loc,"quals":cv_quals,"skills":cv_skills})
                    st.success("✓ Details saved!")

        with c2:
            with st.form("cv_form_experience"):
                st.markdown('<span class="med-card-title">Professional Content</span>',unsafe_allow_html=True)
                cv_summary = st.text_area("Professional Summary", value=st.session_state.cv_data.get("summary",""),
                    placeholder="Board-certified cardiologist with 12 years of experience in interventional procedures. Expertise in PTCA, stenting, and complex PCI. Published researcher with 28 peer-reviewed articles…",height=120)
                cv_exp = st.text_area("Clinical Experience", value=st.session_state.cv_data.get("experience",""),
                    placeholder="Senior Consultant Cardiologist — AIIMS New Delhi (2018–Present)\n• Led cardiac catheterisation lab, performing 400+ procedures annually\n• Reduced door-to-balloon time to under 45 minutes\n\nAssociate Consultant — Fortis Hospitals (2014–2018)\n• Managed complex cardiac ICU cases…",height=180)
                cv_research = st.text_area("Research & Publications (optional)", value=st.session_state.cv_data.get("research",""),
                    placeholder="28 peer-reviewed publications in high-impact journals (JACC, Heart, NEJM)\nCI/PI on 3 multi-centre randomised trials…",height=90)
                saved2 = st.form_submit_button("Save Content", use_container_width=True)
                if saved2:
                    st.session_state.cv_data.update({"summary":cv_summary,"experience":cv_exp,"research":cv_research})
                    st.success("✓ Content saved!")

    with tab_preview:
        if not st.session_state.cv_data.get("name"):
            st.info("💡 Fill in your details in the 'Build Your CV' tab first, then come here to preview and download.")
        else:
            cv = st.session_state.cv_data
            name     = cv.get("name","Your Name")
            spec     = cv.get("spec","Healthcare Professional")
            email    = cv.get("email","email@example.com")
            phone    = cv.get("phone","")
            loc      = cv.get("location","")
            quals    = cv.get("quals","")
            skills   = cv.get("skills","")
            summary  = cv.get("summary","")
            exp      = cv.get("experience","")
            research = cv.get("research","")
            skill_pills = "".join(f'<span style="display:inline-block;background:#edf8f5;border:1px solid #b2ddd5;padding:3px 11px;border-radius:100px;font-size:11px;color:#1a5c45;margin:2px">{s.strip()}</span>' for s in skills.split(",") if s.strip())

            st.markdown(f"""
            <div style="background:#fff;color:#0a1520;padding:36px 40px;border-radius:10px;font-family:'Plus Jakarta Sans',sans-serif;font-size:13px;line-height:1.6;max-width:800px;margin:0 auto;box-shadow:0 20px 60px rgba(0,0,0,.5)">
              <div style="border-bottom:3px solid #0BB89D;padding-bottom:16px;margin-bottom:20px">
                <div style="font-size:24px;font-weight:800;letter-spacing:-.5px;color:#050E1C">{name}</div>
                <div style="color:#0BB89D;font-weight:600;font-size:14px;margin:5px 0 10px">{spec}</div>
                <div style="display:flex;gap:20px;font-size:11px;color:#4a6070;flex-wrap:wrap">
                  {'<span>✉ '+email+'</span>' if email else ''}
                  {'<span>📞 '+phone+'</span>' if phone else ''}
                  {'<span>📍 '+loc+'</span>'   if loc   else ''}
                </div>
              </div>
              {'<div style="margin-bottom:18px"><div style="font-size:9px;letter-spacing:1.5px;text-transform:uppercase;color:#0BB89D;font-weight:700;margin-bottom:7px">QUALIFICATIONS</div><p style="color:#2a3a4a">' + quals + '</p></div>' if quals else ''}
              {'<div style="margin-bottom:18px"><div style="font-size:9px;letter-spacing:1.5px;text-transform:uppercase;color:#0BB89D;font-weight:700;margin-bottom:7px">PROFESSIONAL SUMMARY</div><p style="color:#2a3a4a">' + summary + '</p></div>' if summary else ''}
              {'<div style="margin-bottom:18px"><div style="font-size:9px;letter-spacing:1.5px;text-transform:uppercase;color:#0BB89D;font-weight:700;margin-bottom:7px">CLINICAL EXPERIENCE</div><p style="color:#2a3a4a;white-space:pre-line">' + exp + '</p></div>' if exp else ''}
              {'<div style="margin-bottom:18px"><div style="font-size:9px;letter-spacing:1.5px;text-transform:uppercase;color:#0BB89D;font-weight:700;margin-bottom:7px">RESEARCH & PUBLICATIONS</div><p style="color:#2a3a4a;white-space:pre-line">' + research + '</p></div>' if research else ''}
              {'<div><div style="font-size:9px;letter-spacing:1.5px;text-transform:uppercase;color:#0BB89D;font-weight:700;margin-bottom:7px">CORE SKILLS</div><div>' + skill_pills + '</div></div>' if skills else ''}
              <div style="margin-top:24px;padding-top:12px;border-top:1px solid #eee;font-size:9px;color:#aaa;text-align:center">
                Generated by MedGlobal ATS CV Builder — Healthcare Optimised
              </div>
            </div>""",unsafe_allow_html=True)

            st.markdown("<br>",unsafe_allow_html=True)
            cv_text = f"""
{name}
{spec}
{email} | {phone} | {loc}
{'='*60}
QUALIFICATIONS
{quals}

PROFESSIONAL SUMMARY
{summary}

CLINICAL EXPERIENCE
{exp}

RESEARCH & PUBLICATIONS
{research}

CORE SKILLS
{skills}
{'='*60}
Generated by MedGlobal ATS CV Builder
"""
            st.download_button("⬇ Download CV (Text)", cv_text, file_name=f"CV_{name.replace(' ','_')}.txt", mime="text/plain", use_container_width=False)

    with tab_score:
        st.markdown("#### 🎯 ATS Score Analysis")
        st.markdown("Paste a job description to analyse how well your CV matches this specific role.")
        jd_text = st.text_area("Job Description (paste here for targeted analysis)", height=140, placeholder="Paste the full job description here…")
        if st.button("⚡ Run ATS Analysis", key="ats_btn"):
            cv = st.session_state.cv_data
            all_text = " ".join([cv.get(k,"") for k in ["name","spec","summary","experience","skills","quals","research"]])
            if not all_text.strip():
                st.error("Please build your CV first in the 'Build Your CV' tab.")
            else:
                med_kws = ["MBBS","MD","MRCP","FRCS","clinical","patient","surgery","diagnosis","treatment","hospital","ICU","specialist","consultant","research","published","evidence-based","board-certified","fellowship","residency","ACLS","ATLS","BLS"]
                kw_score = min(100, round(sum(1 for k in med_kws if k.lower() in all_text.lower()) / len(med_kws)*100) + 15)
                fmt_score = 88 if "@" in all_text and len(all_text.split()) > 80 else 65
                len_score = 90 if 100 < len(all_text.split()) < 700 else 60
                jd_score = 0
                if jd_text:
                    jd_words = [w.lower() for w in jd_text.split() if len(w) > 4]
                    matched  = sum(1 for w in jd_words if w in all_text.lower())
                    jd_score = min(100, round(matched / max(len(jd_words),1) * 100))
                    overall = round(kw_score*0.35 + fmt_score*0.2 + len_score*0.15 + jd_score*0.3)
                else:
                    overall = round(kw_score*0.5 + fmt_score*0.3 + len_score*0.2)
                st.session_state.ats_score = {"overall":overall,"kw":kw_score,"fmt":fmt_score,"len":len_score,"jd":jd_score}

        if st.session_state.ats_score:
            sc = st.session_state.ats_score
            overall = sc["overall"]
            c1,c2 = st.columns([1,2])
            with c1:
                clr = "#22D3A0" if overall>=80 else "#0FD6B8" if overall>=60 else "#F9B93A"
                st.plotly_chart(gauge_chart(overall, "ATS Score"), use_container_width=True, key="ats_gauge")
                grade = "Excellent 🏆" if overall>=85 else "Strong ✅" if overall>=70 else "Needs Work ⚠️" if overall>=50 else "Critical ❌"
                st.markdown(f'<div style="text-align:center;font-size:1.125rem;font-weight:700;color:{clr}">{grade}</div>',unsafe_allow_html=True)
            with c2:
                categories = ["Healthcare Keywords","Format & Structure","Content Length"]
                values     = [sc["kw"],sc["fmt"],sc["len"]]
                colors_bar = ["#0FD6B8","#F9B93A","#22D3A0"]
                if jd_text and sc["jd"]:
                    categories.append("JD Keyword Match"); values.append(sc["jd"]); colors_bar.append("#A078F8")
                st.plotly_chart(bar_chart(categories,values,colors_bar,"Score Breakdown"), use_container_width=True, key="ats_bars")

                tips = []
                if sc["kw"]  < 70: tips.append("🔑 Add more healthcare-specific keywords (ACLS, ATLS, specialty procedures)")
                if sc["fmt"] < 80: tips.append("📋 Ensure email and contact info are clearly visible")
                if sc["len"] < 80: tips.append("📏 Aim for 400–700 words for optimal ATS parsing")
                if jd_text and sc["jd"] < 60: tips.append("🎯 Incorporate more keywords from the job description")
                if overall  >= 85: tips.append("⭐ Excellent! Minor optimisations could push you beyond 90")
                if tips:
                    st.markdown("#### 💡 Recommendations")
                    for tip in tips:
                        st.markdown(f'<div style="background:#091830;border-left:3px solid #0FD6B8;border-radius:0 8px 8px 0;padding:.625rem 1rem;margin-bottom:.5rem;font-size:.875rem;color:#94A8C4">{tip}</div>',unsafe_allow_html=True)


# ─── LICENSE TRACKER ──────────────────────────────────────────────────
def page_license():
    topbar("🪪 License Tracker","Manage all your medical licenses globally. Never miss a renewal deadline.")

    col_form, col_status = st.columns([1.2, 1])

    with col_form:
        with st.form("lic_form"):
            st.markdown('<span class="med-card-title">Add New License</span>',unsafe_allow_html=True)
            c1,c2 = st.columns(2)
            with c1: lname = st.text_input("License Name", placeholder="GMC Full Registration")
            with c2: lbody = st.text_input("Issuing Body",  placeholder="General Medical Council")
            c3,c4 = st.columns(2)
            with c3:
                lcountry = st.selectbox("Country / Board", ["🇮🇳 India (MCI/NMC)","🇬🇧 United Kingdom (GMC)","🇺🇸 USA (State Board)","🇦🇺 Australia (AHPRA)","🇨🇦 Canada (CPSO)","🇦🇪 UAE (DHA/HAAD)","🇸🇬 Singapore (SMC)","🌍 WHO / International"])
            with c4: lnum = st.text_input("License Number", placeholder="GMC-1234567")
            c5,c6 = st.columns(2)
            with c5: lissue  = st.date_input("Issue Date",  value=date.today()-timedelta(days=365))
            with c6: lexpiry = st.date_input("Expiry Date", value=date.today()+timedelta(days=365))
            add_lic = st.form_submit_button("+ Add License", use_container_width=True)
            if add_lic:
                if lname:
                    days_left = (lexpiry-date.today()).days
                    status = "expired" if days_left<0 else "expiring" if days_left<60 else "valid"
                    st.session_state.licenses.append({
                        "id": len(st.session_state.licenses)+1,
                        "name":lname,"body":lbody,"country":lcountry,
                        "num":lnum,"issue":str(lissue),"expiry":str(lexpiry),"status":status
                    })
                    if status=="expiring":
                        st.session_state.notifications.insert(0,{"id":len(st.session_state.notifications)+1,"title":f"⚠️ License Added — Renewal Required","desc":f"{lname} expires in {days_left} days.","time":"Just now","col":"amber","read":False})
                    st.success(f"✓ License added: {lname}")
                    st.rerun()
                else:
                    st.error("Please enter a license name.")

        # License list
        st.markdown("#### My Licenses")
        for i, lic in enumerate(st.session_state.licenses):
            exp = datetime.strptime(lic["expiry"],"%Y-%m-%d")
            days_left = (exp.date()-date.today()).days
            if   lic["status"]=="valid":    clr,cls,txt = "#22D3A0","pill-green",f"Valid until {exp.strftime('%b %Y')}"
            elif lic["status"]=="expiring": clr,cls,txt = "#F9B93A","pill-amber",f"Expires in {days_left} days"
            else:                           clr,cls,txt = "#FF4068","pill-red",  f"Expired {abs(days_left)} days ago"
            c1,c2,c3,c4 = st.columns([2.5,2,1.5,0.5])
            with c1:
                st.markdown(f'<div style="padding-top:.5rem"><div class="lic-name">{lic["country"].split()[0]} {lic["name"]}</div><div class="lic-meta">{lic["body"]} {("· #"+lic["num"]) if lic["num"] else ""}</div></div>',unsafe_allow_html=True)
            with c2: st.markdown(f'<div style="padding-top:.5rem;font-size:.8125rem;color:{clr};font-family:\'JetBrains Mono\',monospace">{txt}</div>',unsafe_allow_html=True)
            with c3: st.markdown(f'<div style="padding-top:.375rem"><span class="{cls}">{["Active","Renew Soon","Expired"][["valid","expiring","expired"].index(lic["status"])]}</span></div>',unsafe_allow_html=True)
            with c4:
                if st.button("✕", key=f"del_lic_{lic['id']}", help="Remove"):
                    st.session_state.licenses.pop(i)
                    st.rerun()
            st.markdown('<hr style="margin:.25rem 0;border-color:rgba(15,214,184,.05)">',unsafe_allow_html=True)

    with col_status:
        valid_c   = sum(1 for l in st.session_state.licenses if l["status"]=="valid")
        expiring_c= sum(1 for l in st.session_state.licenses if l["status"]=="expiring")
        expired_c = sum(1 for l in st.session_state.licenses if l["status"]=="expired")
        stat_row([
            (valid_c,   "Active",   "#22D3A0"),
            (expiring_c,"Expiring", "#F9B93A"),
            (expired_c, "Expired",  "#FF4068"),
        ])
        st.markdown("<br>",unsafe_allow_html=True)

        # Status donut
        if st.session_state.licenses:
            labels = ["Active","Expiring","Expired"]
            values = [valid_c, expiring_c, expired_c]
            colors = ["#22D3A0","#F9B93A","#FF4068"]
            fig = go.Figure(go.Pie(labels=labels,values=[max(v,0.01) for v in values],marker_colors=colors,hole=0.6,textinfo="label+percent",textfont=dict(size=11,color="#94A8C4"),sort=False))
            fig.update_layout(**CHART_LAYOUT,height=220,showlegend=False,title=dict(text="License Status",font=dict(size=13,color="#94A8C4")))
            st.plotly_chart(fig, use_container_width=True, key="lic_donut")

        # Renewal timeline bar
        if expiring_c > 0:
            st.markdown('<div class="warning-banner">⚠️ You have licenses expiring within 60 days. Renew them to maintain compliance.</div>',unsafe_allow_html=True)
        st.markdown("#### Global Board Requirements")
        boards_req = [("🇮🇳","MCI/NMC","Annual renewal","pill-amber"),("🇬🇧","GMC","Annual retention fee","pill-teal"),("🇺🇸","State Board","Biennial renewal","pill-blue"),("🇦🇺","AHPRA","Annual renewal","pill-green"),("🇦🇪","DHA/HAAD","3-year renewal","pill-purple")]
        for flag,brd,freq,cls in boards_req:
            st.markdown(f'<div style="display:flex;justify-content:space-between;align-items:center;padding:.5rem .75rem;background:#091830;border-radius:8px;margin-bottom:.375rem"><span style="font-size:.875rem">{flag} {brd}</span><div><span class="{cls}">{freq}</span></div></div>',unsafe_allow_html=True)


# ─── EMERGENCY JOB BOARD ──────────────────────────────────────────────
def page_jobs():
    topbar("🚨 Emergency Job Board","Urgent healthcare vacancies, disaster response missions, and critical staffing — updated in real-time.")
    c_live_r, c_live_c = st.columns([5,1])
    with c_live_r: st.markdown('<span class="pill-red">🔴 340 Live Deployments</span> &nbsp; <span class="pill-teal">Active in 94 countries</span>',unsafe_allow_html=True)
    with c_live_c: st.markdown(f'<div style="text-align:right;font-size:.75rem;color:#4A6080">Updated {datetime.now().strftime("%H:%M")}</div>',unsafe_allow_html=True)
    st.markdown("<br>",unsafe_allow_html=True)

    # Filters
    with st.expander("🔍 Filter Jobs", expanded=True):
        fc1,fc2,fc3,fc4 = st.columns(4)
        with fc1: spec_f = st.selectbox("Specialty", ["All Specialties","Emergency Medicine","Surgery","Critical Care","Cardiology","General Practice","Nursing","Anaesthesiology","Psychiatry"])
        with fc2: country_f = st.selectbox("Country", ["All Countries","India","UK","UAE","Australia","USA","Humanitarian"])
        with fc3: type_f = st.selectbox("Type", ["All Types","Permanent","Locum","Emergency Deploy","Remote","Humanitarian"])
        with fc4: urgency_f = st.selectbox("Urgency", ["All","Urgent Only","Non-Urgent"])

    # Job list
    for job in JOBS_DATA:
        # Filtering logic
        if spec_f != "All Specialties" and spec_f.lower() not in job["specialty"].lower(): continue
        if country_f != "All Countries" and country_f.lower() not in job["location"].lower() and country_f != "Humanitarian": continue
        if type_f != "All Types" and type_f.lower() not in job["type"].lower(): continue
        if urgency_f == "Urgent Only" and not job["urgent"]: continue
        if urgency_f == "Non-Urgent" and job["urgent"]: continue

        already_applied = job["title"] in st.session_state.applied_jobs
        urgent_cls = "urgent" if job["urgent"] else ""
        tag_html = "".join(f'<span class="pill-teal">{t}</span>' for t in job["tags"])
        urgent_tag = '<span class="pill-red">🔴 Urgent</span>' if job["urgent"] else ""

        c1, c2 = st.columns([5.5, 1])
        with c1:
            st.markdown(f"""
            <div class="job-card {urgent_cls}">
              <div style="display:flex;gap:14px;align-items:flex-start">
                <div style="font-size:1.75rem;flex-shrink:0">{job["emoji"]}</div>
                <div style="flex:1">
                  <div class="job-title">{job["title"]}</div>
                  <div class="job-meta">📍 {job["location"]} &nbsp;|&nbsp; 💰 {job["pay"]} &nbsp;|&nbsp; 🩺 {job["specialty"]}</div>
                  <div style="margin-top:.5rem">{urgent_tag} {tag_html}</div>
                </div>
              </div>
            </div>""",unsafe_allow_html=True)
        with c2:
            st.markdown("<div style='margin-top:.75rem'></div>",unsafe_allow_html=True)
            if already_applied:
                st.markdown('<span class="pill-green">Applied ✓</span>',unsafe_allow_html=True)
            else:
                btn_key = f"apply_{job['title'][:20].replace(' ','_')}"
                if st.button("Apply Now" if not job["urgent"] else "🚨 Apply Now", key=btn_key, use_container_width=True):
                    st.session_state.applied_jobs.append(job["title"])
                    st.session_state.notifications.insert(0,{"id":len(st.session_state.notifications)+1,"title":f"📋 Application Submitted","desc":f"You applied to: {job['title'][:45]}…","time":"Just now","col":"teal","read":False})
                    st.success(f"✓ Applied to: {job['title'][:40]}…")
                    st.rerun()

    # Stats summary at bottom
    st.markdown("<br>",unsafe_allow_html=True)
    sa,sb,sc,sd = st.columns(4)
    sa.metric("Urgent Openings", "340", "+28 today")
    sb.metric("Countries Active", "94", "Worldwide")
    sc.metric("Telemedicine Roles", "128", "Remote-friendly")
    sd.metric("Humanitarian Missions", "23", "MSF/WHO/IFRC")


# ─── DEPLOYMENT READINESS ─────────────────────────────────────────────
def page_readiness():
    topbar("🎖️ Deployment Readiness","Build your profile for emergency, humanitarian, and rapid-response medical deployments.")

    col_check, col_score = st.columns([1.3, 1])

    with col_check:
        st.markdown("#### Readiness Checklist")
        st.markdown("*Click each item to toggle completion status.*")
        for item, done in list(st.session_state.readiness_items.items()):
            row_cls = "chk-row chk-done" if done else "chk-row"
            icon    = "✅" if done else "⬜"
            descs   = {
                "Valid Passport (2+ years)":"Required for all international deployments",
                "Primary Medical License Active":"At least one valid license in home country",
                "ACLS / BLS Certification":"Advanced Cardiac Life Support certified",
                "Yellow Fever Vaccination":"Required for Africa & South America missions",
                "International Travel Insurance":"Comprehensive medical cover required",
                "Tropical Medicine Training":"Recommended for LMIC deployments",
                "ATLS Certification":"Advanced Trauma Life Support",
                "WHO EMT Training":"Required for humanitarian deployments",
            }
            desc = descs.get(item,"")
            if st.checkbox(f"{icon} **{item}** — {desc}", value=done, key=f"rdy_{item}"):
                st.session_state.readiness_items[item] = True
            else:
                st.session_state.readiness_items[item] = False

        # Availability calendar text input
        st.markdown("#### Availability")
        c1,c2 = st.columns(2)
        with c1: avail_from = st.date_input("Available From", value=date.today()+timedelta(days=7), key="avail_from")
        with c2: avail_to   = st.date_input("Available Until", value=date.today()+timedelta(days=90),key="avail_to")
        avail_note = st.text_input("Notes", placeholder="Can deploy within 48hrs notice", key="avail_note")
        if st.button("Save Availability", key="save_avail"):
            st.success(f"✓ Availability saved: {avail_from} to {avail_to}")

    with col_score:
        done_count = sum(1 for v in st.session_state.readiness_items.values() if v)
        total_items = len(st.session_state.readiness_items)
        pct = round(done_count / total_items * 100)

        st.markdown("#### Readiness Score")
        st.plotly_chart(gauge_chart(pct, "Readiness Score"), use_container_width=True, key="rdy_gauge")
        st.markdown(f'<div style="text-align:center;font-size:.875rem;color:#94A8C4">{done_count} of {total_items} requirements met</div>',unsafe_allow_html=True)
        st.markdown("<br>",unsafe_allow_html=True)
        grade = "🟢 Fully Deployment Ready" if pct==100 else "🟡 Nearly Ready" if pct>=75 else "🟠 Partially Ready" if pct>=50 else "🔴 Not Yet Ready"
        st.markdown(f'<div style="text-align:center;font-size:1rem;font-weight:700;margin-bottom:1.5rem">{grade}</div>',unsafe_allow_html=True)

        st.progress(pct / 100)
        st.markdown("<br>",unsafe_allow_html=True)

        st.markdown("#### Deployment Partners")
        orgs = [("🌍","MSF — Médecins Sans Frontières","23 active missions","Apply to MSF"),("🏥","WHO Emergency Medical Teams","Roster open","Apply to WHO"),("🔴","IFRC — Red Cross","Disaster network","Apply to IFRC"),("🌐","UN OCHA","Humanitarian coordination","Apply to OCHA")]
        for emoji,name,status,btn_label in orgs:
            c1,c2 = st.columns([3,1])
            with c1:
                st.markdown(f'<div style="padding:.625rem;background:#091830;border-radius:8px;margin-bottom:.375rem"><div style="font-size:.875rem;font-weight:600">{emoji} {name}</div><div style="font-size:.75rem;color:#94A8C4;margin-top:2px">{status}</div></div>',unsafe_allow_html=True)
            with c2:
                st.markdown("<div style='margin-top:.4rem'></div>",unsafe_allow_html=True)
                if st.button("Apply", key=f"org_{name[:8]}", use_container_width=True):
                    st.success(f"✓ Application submitted to {name.split('—')[0].strip()}")


# ─── TRAINING & COURSES ───────────────────────────────────────────────
def page_courses():
    topbar("🎓 Training & CME Courses","2,800+ accredited online courses from leading medical institutions. Earn verified CME credits.")

    fc1,fc2,fc3,fc4 = st.columns(4)
    with fc1: search_q = st.text_input("🔍 Search courses", placeholder="e.g. ACLS, Cardiology, POCUS")
    with fc2: cat_f = st.selectbox("Category", ["All","Cardiology","Neurology","Critical Care","Emergency","Oncology","Research","Psychiatry","Paediatrics","Haematology"])
    with fc3: board_f = st.selectbox("Board", ["All Boards","MCI","GMC","ACGME","AMC","WHO","RCPSC"])
    with fc4: price_f = st.selectbox("Price", ["All","Free Only","Paid"])
    st.markdown("<br>",unsafe_allow_html=True)

    cols = st.columns(3)
    col_idx = 0
    for course in COURSES_DATA:
        if search_q and search_q.lower() not in course["title"].lower() and search_q.lower() not in course["desc"].lower(): continue
        if cat_f != "All" and cat_f.lower() not in course["category"].lower(): continue
        if board_f != "All Boards" and board_f not in course["board"]: continue
        if price_f == "Free Only" and course["price"] != "Free": continue
        if price_f == "Paid" and course["price"] == "Free": continue

        already = course["title"] in st.session_state.enrolled_courses
        with cols[col_idx % 3]:
            st.markdown(f"""
            <div class="course-card">
              <div class="course-banner" style="background:{course['bg']}">{course["emoji"]}</div>
              <div class="course-body">
                <div class="course-title">{course["title"]}</div>
                <div class="course-desc">{course["desc"]}</div>
                <div style="margin-bottom:.75rem">
                  <span class="pill-teal">{course["board"]}</span>
                  <span class="pill-blue">{course["duration"]}</span>
                  <span class="pill-purple">{course["credits"]} CME cr</span>
                </div>
              </div>
            </div>""",unsafe_allow_html=True)
            enrol_key = f"enrol_{course['title'][:15].replace(' ','_')}"
            if already:
                st.markdown('<span class="pill-green" style="width:100%;text-align:center;display:block;padding:6px">✓ Enrolled</span>',unsafe_allow_html=True)
            else:
                label = f"Enrol Free" if course["price"]=="Free" else f"Enrol — {course['price']}"
                if st.button(label, key=enrol_key, use_container_width=True):
                    st.session_state.enrolled_courses.append(course["title"])
                    st.session_state.notifications.insert(0,{"id":len(st.session_state.notifications)+1,"title":f"🎓 Enrolled: {course['title'][:35]}","desc":f"{course['credits']} CME credits upon completion.","time":"Just now","col":"teal","read":False})
                    st.success(f"✓ Enrolled in {course['title'][:35]}… ({course['credits']} credits on completion)")
                    st.rerun()
        col_idx += 1

    if col_idx == 0:
        st.info("No courses match your filters. Try broadening your search.")

    st.markdown("<br>",unsafe_allow_html=True)
    st.markdown("#### 📊 My Enrolled Courses")
    if not st.session_state.enrolled_courses:
        st.markdown('<div style="color:#4A6080;font-size:.875rem">You have not enrolled in any courses yet.</div>',unsafe_allow_html=True)
    else:
        for ct in st.session_state.enrolled_courses:
            cd = next((c for c in COURSES_DATA if c["title"]==ct), None)
            if cd:
                st.markdown(f'<div style="display:flex;justify-content:space-between;align-items:center;padding:.625rem .875rem;background:#091830;border-radius:8px;margin-bottom:.375rem"><span style="font-size:.875rem">{cd["emoji"]} {cd["title"]}</span><span class="pill-teal">{cd["credits"]} credits</span></div>',unsafe_allow_html=True)


# ─── TELEMEDICINE NETWORK ─────────────────────────────────────────────
def page_tele():
    topbar("📡 Telemedicine Network","Manage your global telemedicine availability, consultation rates, and platform connections.")

    col_avail, col_platforms = st.columns([1.2, 1])

    with col_avail:
        with st.form("tele_form"):
            st.markdown('<span class="med-card-title">My Availability Settings</span>',unsafe_allow_html=True)
            c1,c2 = st.columns(2)
            with c1:
                status = st.selectbox("Availability Status", ["🟢 Available Now","🟡 Available Today","🔴 Not Available"], index=["🟢 Available Now","🟡 Available Today","🔴 Not Available"].index(st.session_state.tele_status) if st.session_state.tele_status in ["🟢 Available Now","🟡 Available Today","🔴 Not Available"] else 0)
            with c2:
                rate = st.text_input("Consultation Rate", value=st.session_state.tele_rate, placeholder="₹1,500 / consultation")
            c3,c4 = st.columns(2)
            with c3:
                langs = st.text_input("Languages", value=st.session_state.tele_langs, placeholder="English, Hindi, Arabic")
            with c4:
                timezone = st.text_input("Time Zone", placeholder="IST (UTC+5:30)")
            platforms_active = st.multiselect("Active Platforms", ["Practo","Tata Health","Teladoc","Babylon Health","Apollo 24|7","DoctorOnDemand","NHS Attend Anywhere"], default=["Practo","Tata Health"])
            specs_listed = st.text_input("Consultation Specialties", placeholder="Cardiology, Internal Medicine, Preventive Health")
            saved_t = st.form_submit_button("Save Availability", use_container_width=True)
            if saved_t:
                st.session_state.tele_status = status
                st.session_state.tele_rate   = rate
                st.session_state.tele_langs  = langs
                st.success("✓ Availability updated successfully!")

        st.markdown("#### 📊 This Month's Performance")
        m1,m2,m3,m4 = st.columns(4)
        m1.metric("Consultations","38","↑ 12 vs last month")
        m2.metric("Revenue","₹57K","↑ 18%")
        m3.metric("Rating","4.9 ⭐","Excellent")
        m4.metric("Countries","12","Global reach")

        st.markdown("#### 📈 Weekly Consultations")
        weeks = ["W1","W2","W3","W4"]
        consults = [8,11,9,10]
        st.plotly_chart(line_chart(weeks,consults,"Consultations per Week"),use_container_width=True,key="tele_line")

    with col_platforms:
        st.markdown("#### Connected Platforms")
        for p in TELE_PLATFORMS:
            scol = {"green":"#22D3A0","amber":"#F9B93A","red":"#FF4068"}[p["status"]]
            slbl = {"green":"Active","amber":"Paused","red":"Inactive"}[p["status"]]
            st.markdown(f"""
            <div class="tele-row">
              <div style="font-size:1.75rem;flex-shrink:0">{p["emoji"]}</div>
              <div style="flex:1">
                <div class="tele-name">{p["name"]}</div>
                <div class="tele-region">{p["region"]}</div>
              </div>
              <div style="text-align:right">
                <div style="display:flex;align-items:center;gap:6px;justify-content:flex-end;margin-bottom:4px">
                  <div style="width:7px;height:7px;border-radius:50%;background:{scol}"></div>
                  <span style="font-size:.78rem;color:#94A8C4">{slbl}</span>
                </div>
                <div style="font-size:.75rem;color:#4A6080">{p['sessions']} sessions · {p['earn']}</div>
              </div>
            </div>""",unsafe_allow_html=True)
        st.markdown("<br>",unsafe_allow_html=True)
        if st.button("+ Connect New Platform", key="add_tele_platform"):
            st.info("Platform directory opening soon. Contact support to add custom integrations.")

        st.markdown("#### 🌍 Remote Licensing Requirements")
        req_data = [("🇮🇳","India","Telemedicine Guidelines 2020"),("🇬🇧","UK","GMC Remote Prescribing"),("🇺🇸","USA","State-specific telehealth"),("🇦🇺","Australia","AHPRA Telehealth Policy")]
        for flag,country,policy in req_data:
            st.markdown(f'<div style="padding:.5rem .75rem;background:#091830;border-radius:7px;margin-bottom:.375rem;font-size:.8125rem"><strong>{flag} {country}</strong> &nbsp; <span style="color:#94A8C4">{policy}</span></div>',unsafe_allow_html=True)


# ─── HEALTHCARE TALENT POOL ───────────────────────────────────────────
def page_talent():
    topbar("🏥 Healthcare Talent Pool","Discover and connect with 148,000+ verified healthcare professionals worldwide.")

    fc1,fc2,fc3,fc4 = st.columns(4)
    with fc1: search_t = st.text_input("🔍 Search professionals", placeholder="Name or specialty")
    with fc2: spec_t = st.selectbox("Specialty", ["All","Cardiology","Emergency Medicine","Surgery","Anaesthesia","Paediatrics","Nursing","Oncology","Neurology","Radiology","Psychiatry","Infectious Disease","Obs & Gynae"])
    with fc3: country_t = st.selectbox("Country", ["All","India","UK","UAE","Ghana","Australia","Brazil","Japan","Kenya","KSA"])
    with fc4: avail_t = st.selectbox("Availability", ["All","Available Now","Not Available"])
    st.markdown("<br>",unsafe_allow_html=True)

    cols = st.columns(4)
    col_idx = 0
    for prof in TALENT_DATA:
        if search_t and search_t.lower() not in prof["name"].lower() and search_t.lower() not in prof["spec"].lower(): continue
        if spec_t != "All" and spec_t.lower() not in prof["spec"].lower(): continue
        if country_t != "All" and country_t.lower() not in prof["loc"].lower(): continue
        if avail_t == "Available Now" and not prof["avail"]: continue
        if avail_t == "Not Available" and prof["avail"]: continue

        avail_dot = "🟢" if prof["avail"] else "🔴"
        avail_txt = "Available" if prof["avail"] else "Not Available"
        tag_html  = "".join(f'<span class="pill-teal" style="font-size:.6rem">{t}</span>' for t in prof["tags"])

        with cols[col_idx % 4]:
            st.markdown(f"""
            <div class="talent-card">
              <div class="talent-avatar" style="background:{prof['bg']};margin:0 auto .875rem">{prof["init"]}</div>
              <div class="talent-name">{prof["name"]}</div>
              <div class="talent-spec">{prof["spec"]}</div>
              <div class="talent-loc">📍 {prof["loc"]} · {prof["exp"]}</div>
              <div style="margin-bottom:.75rem">{tag_html}</div>
              <div style="font-size:.78rem;color:#94A8C4;margin-bottom:.875rem">{avail_dot} {avail_txt}</div>
            </div>""",unsafe_allow_html=True)
            conn_key = f"conn_{prof['name'][:10].replace(' ','_')}"
            if st.button("Connect", key=conn_key, use_container_width=True):
                st.success(f"✓ Connection request sent to {prof['name']}")
        col_idx += 1

    if col_idx == 0:
        st.info("No professionals match your filters.")

    st.markdown("<br>",unsafe_allow_html=True)
    st.markdown('<div style="text-align:center;color:#4A6080;font-size:.875rem">Showing featured profiles. <strong style="color:#0FD6B8">148,000+</strong> verified professionals in the full database.</div>',unsafe_allow_html=True)


# ─── CAREER SERVICES ──────────────────────────────────────────────────
def page_career():
    topbar("🧭 Career Services","Expert career coaching, mock interviews, salary benchmarking, and personalised career roadmaps.")

    tab_advisory, tab_interview, tab_coaches, tab_sessions = st.tabs(["📅 Book Advisory","🎙️ Mock Interviews","👨‍⚕️ Our Coaches","📋 My Sessions"])

    with tab_advisory:
        col_form, col_info = st.columns([1.2, 1])
        with col_form:
            with st.form("advisory_form"):
                st.markdown('<span class="med-card-title">Book a 1-on-1 Advisory Session</span>',unsafe_allow_html=True)
                coach_sel = st.selectbox("Select Coach", [f"{c['name']} — {c['spec']} ({c['exp']})" for c in COACHES_DATA])
                session_type = st.selectbox("Session Type", ["Career Roadmap (60 min)","CV & Interview Prep (45 min)","Salary Negotiation (30 min)","International Career Transition (60 min)","Specialty Change Strategy (60 min)","NHS / NHS Equivalent Pathway (60 min)"])
                c1,c2 = st.columns(2)
                with c1: sess_date = st.date_input("Preferred Date", value=date.today()+timedelta(days=3))
                with c2: sess_time = st.selectbox("Preferred Time", ["09:00 AM","10:00 AM","11:00 AM","02:00 PM","03:00 PM","04:00 PM","05:00 PM"])
                notes_adv = st.text_area("What do you want to focus on?", placeholder="e.g. I'm considering a move from India to the UK and need guidance on the GMC registration pathway…", height=90)
                submitted_adv = st.form_submit_button("Book Advisory Session →", use_container_width=True)
                if submitted_adv:
                    coach_name = coach_sel.split("—")[0].strip()
                    st.session_state.career_sessions.append({
                        "type":"Advisory","icon":"🧭","coach":coach_name,
                        "session_type":session_type,"date":str(sess_date),"time":sess_time,"status":"Confirmed"
                    })
                    st.session_state.notifications.insert(0,{"id":len(st.session_state.notifications)+1,"title":f"🧭 Advisory Session Booked","desc":f"{session_type} with {coach_name} on {sess_date.strftime('%d %b %Y')} at {sess_time}.","time":"Just now","col":"teal","read":False})
                    st.success(f"✓ Advisory session booked with {coach_name} on {sess_date.strftime('%d %b %Y')} at {sess_time}!")
                    st.rerun()

        with col_info:
            st.markdown("#### What to Expect")
            expects = [("🗺️","Personalised Career Roadmap","A tailored 90-day action plan built around your specialty, location, and goals."),("💬","Confidential 1-on-1 Session","All sessions are private and recorded only with your consent."),("📧","Post-Session Summary","Receive a written summary and resource list within 24 hours."),("🔄","Follow-up Check-in","Complimentary 15-min follow-up included with every session.")]
            for icon,title,desc in expects:
                st.markdown(f'<div style="display:flex;gap:.75rem;padding:.75rem;background:#091830;border-radius:8px;margin-bottom:.5rem"><span style="font-size:1.25rem;flex-shrink:0">{icon}</span><div><div style="font-size:.875rem;font-weight:600;color:#E4EDF8;margin-bottom:2px">{title}</div><div style="font-size:.8125rem;color:#94A8C4;line-height:1.45">{desc}</div></div></div>',unsafe_allow_html=True)

            st.markdown("#### Salary Benchmarks")
            roles = [("Emergency Physician — India","₹1.8L–₹4.5L/mo"),("NHS Consultant — UK","£100K–£150K/yr"),("Specialist — UAE","AED 45K–80K/mo"),("Consultant — Australia","AU$220K–350K/yr")]
            for role,salary in roles:
                st.markdown(f'<div style="display:flex;justify-content:space-between;align-items:center;padding:.5rem .75rem;background:#091830;border-radius:7px;margin-bottom:.375rem;font-size:.8125rem"><span style="color:#94A8C4">{role}</span><span style="color:#F9B93A;font-weight:600">{salary}</span></div>',unsafe_allow_html=True)

    with tab_interview:
        col_f, col_g = st.columns([1.2, 1])
        with col_f:
            with st.form("interview_form"):
                st.markdown('<span class="med-card-title">Schedule a Mock Interview</span>',unsafe_allow_html=True)
                int_type = st.selectbox("Interview Type", ["NHS Consultant Panel","AIIMS / PGI Consultant","Fellowship Application","IMG Assessment (PLAB/AMC)","MSF / WHO Mission","Private Hospital — India","Specialist — UAE/KSA"])
                int_format = st.selectbox("Format", ["AI-Powered (Instant, 24/7)","Live Human Coach","Panel Simulation (3 interviewers)","Technical + Clinical Case"])
                int_specialty = st.selectbox("Specialty Focus", ["General","Emergency Medicine","Surgery","Cardiology","Anaesthesia","Paediatrics","Psychiatry","Radiology","Internal Medicine"])
                c1,c2 = st.columns(2)
                with c1: int_date = st.date_input("Date", value=date.today()+timedelta(days=2), key="int_date")
                with c2: int_time = st.selectbox("Time", ["09:00 AM","10:00 AM","11:00 AM","01:00 PM","02:00 PM","03:00 PM","04:00 PM"])
                submitted_int = st.form_submit_button("Schedule Interview →", use_container_width=True)
                if submitted_int:
                    st.session_state.career_sessions.append({
                        "type":"Mock Interview","icon":"🎙️","coach":f"{int_format} — {int_type}",
                        "session_type":f"{int_specialty} — {int_format}","date":str(int_date),"time":int_time,"status":"Scheduled"
                    })
                    st.session_state.notifications.insert(0,{"id":len(st.session_state.notifications)+1,"title":f"🎙️ Interview Simulation Scheduled","desc":f"{int_type} on {int_date.strftime('%d %b %Y')} at {int_time}.","time":"Just now","col":"teal","read":False})
                    st.success(f"✓ Mock interview scheduled: {int_date.strftime('%d %b %Y')} at {int_time}!")
                    st.rerun()

        with col_g:
            st.markdown("#### Interview Performance Tracker")
            if len(st.session_state.career_sessions) > 0:
                months = ["Oct","Nov","Dec","Jan","Feb","Mar"]
                scores = [random.randint(55,92) for _ in months]
                st.plotly_chart(line_chart(months,scores,"Interview Score Trend (%)","#A078F8"),use_container_width=True,key="int_chart")
            else:
                st.markdown('<div style="background:#091830;border-radius:10px;padding:2rem;text-align:center;color:#4A6080;font-size:.875rem">Complete your first mock interview to see your progress chart.</div>',unsafe_allow_html=True)
            st.markdown("#### How It Works")
            steps = [("1️⃣","Select Interview Type","Choose the role and interview format that matches your target position."),("2️⃣","Receive Briefing","Get role-specific prep materials and common questions 24 hrs before."),("3️⃣","Complete Interview","AI or live coach evaluates your answers in real time."),("4️⃣","Get Scored Report","Receive detailed feedback on content, clarity, and clinical reasoning.")]
            for step,title,desc in steps:
                st.markdown(f'<div style="display:flex;gap:.75rem;padding:.625rem;background:#091830;border-radius:8px;margin-bottom:.375rem"><span style="font-size:1.125rem;flex-shrink:0">{step}</span><div><div style="font-size:.875rem;font-weight:600;color:#E4EDF8;margin-bottom:1px">{title}</div><div style="font-size:.78rem;color:#94A8C4">{desc}</div></div></div>',unsafe_allow_html=True)

    with tab_coaches:
        st.markdown('<span class="med-card-title">Our Verified Expert Coaches</span><br><br>',unsafe_allow_html=True)
        c_cols = st.columns(2)
        for i, coach in enumerate(COACHES_DATA):
            with c_cols[i % 2]:
                st.markdown(f"""
                <div class="coach-card">
                  <div style="display:flex;gap:.875rem;align-items:flex-start">
                    <div style="width:50px;height:50px;border-radius:50%;background:{coach['bg']};display:flex;align-items:center;justify-content:center;font-weight:800;font-size:1rem;color:#fff;flex-shrink:0">{coach['init']}</div>
                    <div style="flex:1">
                      <div style="font-size:.9375rem;font-weight:700;color:#E4EDF8;margin-bottom:2px">{coach['name']}</div>
                      <div style="font-size:.8125rem;color:#0FD6B8;margin-bottom:5px">{coach['spec']} · {coach['exp']} experience</div>
                      <div style="font-size:.78rem;color:#94A8C4">⭐ {coach['rating']} · {coach['sessions']:,} sessions completed</div>
                    </div>
                    <div style="text-align:right;flex-shrink:0">
                      <div style="font-size:1rem;font-weight:700;color:#F9B93A">{coach['price']}</div>
                    </div>
                  </div>
                </div>""",unsafe_allow_html=True)
                bk = f"bk_{coach['name'][:8].replace(' ','_')}"
                if st.button(f"Book {coach['name'].split()[0]}", key=bk, use_container_width=True):
                    st.success(f"✓ Booking request sent to {coach['name']}")

    with tab_sessions:
        st.markdown("#### Your Upcoming & Past Sessions")
        if not st.session_state.career_sessions:
            st.markdown('<div style="color:#4A6080;font-size:.875rem;padding:1rem 0">No sessions booked yet. Use the tabs above to schedule.</div>',unsafe_allow_html=True)
        else:
            for sess in reversed(st.session_state.career_sessions):
                status_cls = "pill-teal" if sess["status"]=="Confirmed" else "pill-amber" if sess["status"]=="Scheduled" else "pill-green"
                st.markdown(f"""
                <div class="session-row">
                  <span style="font-size:1.375rem">{sess['icon']}</span>
                  <div style="flex:1">
                    <div style="font-size:.9375rem;font-weight:600;color:#E4EDF8">{sess['type']} — {sess['coach']}</div>
                    <div style="font-size:.8125rem;color:#94A8C4;margin-top:2px">{sess['session_type']} &nbsp;|&nbsp; 📅 {sess['date']} at {sess['time']}</div>
                  </div>
                  <span class="{status_cls}">{sess['status']}</span>
                </div>""",unsafe_allow_html=True)


# ─── NOTIFICATIONS ────────────────────────────────────────────────────
def page_notifications():
    unread = sum(1 for n in st.session_state.notifications if not n["read"])
    topbar(f"🔔 Notifications",f"{unread} unread notification{'s' if unread!=1 else ''}")

    col_notifs, col_prefs = st.columns([1.5, 1])

    with col_notifs:
        c1,c2 = st.columns([3,1])
        with c1: st.markdown(f"**{len(st.session_state.notifications)} total** · **{unread} unread**")
        with c2:
            if st.button("Mark All Read", key="mark_all"):
                for n in st.session_state.notifications: n["read"] = True
                st.success("✓ All notifications marked as read")
                st.rerun()
        if st.button("🗑 Clear All Read", key="clear_read"):
            st.session_state.notifications = [n for n in st.session_state.notifications if not n["read"]]
            st.rerun()
        st.markdown("<br>",unsafe_allow_html=True)

        col_map = {"teal":"#0FD6B8","amber":"#F9B93A","crimson":"#FF4068","purple":"#A078F8","blue":"#4B8EF5","green":"#22D3A0"}
        for i, n in enumerate(st.session_state.notifications):
            border_col = col_map.get(n["col"],"#0FD6B8")
            unread_dot = '<div class="unread-dot"></div>' if not n["read"] else '<div style="width:7px"></div>'
            st.markdown(f"""
            <div class="notif-item" style="border-left:3px solid {border_col}{'88' if n['read'] else ''}">
              <div class="notif-icon">{n['title'].split()[0]}</div>
              <div style="flex:1">
                <div class="notif-title" style="{'color:#4A6080' if n['read'] else ''}">{n['title']}</div>
                <div class="notif-desc">{n['desc']}</div>
                <div class="notif-time">{n['time']}</div>
              </div>
              {unread_dot}
            </div>""",unsafe_allow_html=True)
            c1n,c2n = st.columns([4,1])
            with c2n:
                if not n["read"]:
                    if st.button("Read", key=f"read_{n['id']}", use_container_width=True):
                        st.session_state.notifications[i]["read"] = True; st.rerun()

    with col_prefs:
        st.markdown("#### ⚙️ Notification Preferences")
        for pref, enabled in list(st.session_state.notif_prefs.items()):
            new_val = st.toggle(pref, value=enabled, key=f"np_{pref.replace(' ','_')}")
            st.session_state.notif_prefs[pref] = new_val
        st.markdown("<br>",unsafe_allow_html=True)
        if st.button("Save Preferences", key="save_notif_prefs"):
            st.success("✓ Notification preferences saved!")

        st.markdown("#### 📊 Activity Summary")
        st.metric("Total Notifications",  len(st.session_state.notifications))
        st.metric("Unread",               unread)
        st.metric("Jobs Applied",         len(st.session_state.applied_jobs))
        st.metric("Courses Enrolled",     len(st.session_state.enrolled_courses))


# ─── SETTINGS ─────────────────────────────────────────────────────────
def page_settings():
    topbar("⚙️ Profile & Settings","Manage your account, professional profile, and subscription.")

    tab_profile, tab_sub, tab_security = st.tabs(["👤 Profile","💎 Subscription","🔐 Security"])

    with tab_profile:
        col_prof, col_notif = st.columns(2)
        with col_prof:
            with st.form("profile_form"):
                st.markdown('<span class="med-card-title">Professional Profile</span>',unsafe_allow_html=True)
                pf_name  = st.text_input("Full Name & Title", value=st.session_state.user_name, placeholder="Dr. Sarah Ahmed")
                pf_spec  = st.text_input("Specialty", value=st.session_state.user_specialty, placeholder="Interventional Cardiologist")
                pf_email = st.text_input("Email", value=st.session_state.user_email, placeholder="sarah@hospital.org")
                pf_phone = st.text_input("Phone", placeholder="+91 98765 43210")
                pf_loc   = st.text_input("Location", placeholder="New Delhi, India")
                pf_bio   = st.text_area("Professional Bio", value=st.session_state.profile_bio, placeholder="Brief professional biography…",height=90)
                pf_yoe   = st.selectbox("Years of Experience", ["< 2 years","2–5 years","5–10 years","10–15 years","15–20 years","20+ years"])
                pf_save  = st.form_submit_button("Save Profile", use_container_width=True)
                if pf_save:
                    st.session_state.user_name    = pf_name
                    st.session_state.user_specialty = pf_spec
                    st.session_state.user_email   = pf_email
                    st.session_state.profile_bio  = pf_bio
                    st.success("✓ Profile updated successfully!")
                    st.rerun()

        with col_notif:
            st.markdown('<span class="med-card-title">Notification Preferences</span>',unsafe_allow_html=True)
            for pref, enabled in list(st.session_state.notif_prefs.items()):
                new_val = st.toggle(pref, value=enabled, key=f"sp_{pref.replace(' ','_')}")
                st.session_state.notif_prefs[pref] = new_val
            st.markdown("<br>",unsafe_allow_html=True)
            if st.button("Save Notification Settings", use_container_width=True, key="save_notif_settings"):
                st.success("✓ Notification preferences saved!")

    with tab_sub:
        st.markdown("#### 💎 Your Current Plan")
        current = st.session_state.user_plan
        plan_col = {"Free":"#4A6080","Professional":"#0FD6B8","Growth":"#F9B93A","Elite":"#A078F8"}.get(current,"#4A6080")
        st.markdown(f"""
        <div style="background:rgba({{'#4A6080':'74,96,128','#0FD6B8':'15,214,184','#F9B93A':'249,185,58','#A078F8':'160,120,248'}}.get('{plan_col}','74,96,128'),.06);border:1px solid {plan_col}44;border-radius:12px;padding:1.25rem 1.5rem;margin-bottom:1.5rem">
          <div style="font-size:1.25rem;font-weight:800;color:{plan_col}">{current} Plan</div>
          <div style="font-size:.875rem;color:#94A8C4;margin-top:.25rem">{PLANS[current]['price']} {PLANS[current]['per']}</div>
        </div>""",unsafe_allow_html=True)

        st.markdown("#### 🚀 Available Plans")
        plan_cols = st.columns(4)
        plan_names = ["Free","Professional","Growth","Elite"]
        for i,(pname,pcol) in enumerate(zip(plan_names,plan_cols)):
            plan = PLANS[pname]
            is_current = pname == current
            is_featured = pname == "Professional"
            with pcol:
                border_c = "#088A77" if is_featured else "rgba(15,214,184,.1)"
                ribbon = '<div style="background:linear-gradient(90deg,#088A77,#0FD6B8);color:#fff;font-size:.6rem;font-weight:800;letter-spacing:.1em;text-transform:uppercase;padding:3px 12px;border-radius:100px;text-align:center;margin-bottom:.75rem">Most Popular</div>' if is_featured else ""
                feats = "".join(f'<div class="plan-feat"><span class="ck">✦</span> {f}</div>' for f in PLAN_FEATURES.get(pname,[]))
                current_badge = f'<div style="background:rgba(15,214,184,.08);border:1px solid rgba(15,214,184,.25);border-radius:8px;padding:.375rem .75rem;text-align:center;font-size:.75rem;font-weight:700;color:#0FD6B8;margin-top:.75rem">✓ Current Plan</div>' if is_current else ""
                st.markdown(f"""
                <div class="plan-card {'featured' if is_featured else ''}" style="border-color:{border_c}">
                  {ribbon}
                  <div class="plan-name">{pname.upper()}</div>
                  <div class="plan-price"><sup>₹</sup>{plan['price'].replace('₹','')} <span class="plan-per">{plan['per']}</span></div>
                  <hr style="border-color:rgba(15,214,184,.08);margin:.875rem 0">
                  {feats}
                  {current_badge}
                </div>""",unsafe_allow_html=True)
                if not is_current and pname != "Free":
                    up_key = f"upgrade_{pname}"
                    if st.button(f"Upgrade to {pname}", key=up_key, use_container_width=True):
                        st.session_state.user_plan = pname
                        st.session_state.notifications.insert(0,{"id":len(st.session_state.notifications)+1,"title":f"🎉 Upgraded to {pname} Plan!","desc":f"Your {pname} plan is now active. Enjoy the full MedGlobal experience.","time":"Just now","col":"teal","read":False})
                        st.success(f"🎉 Successfully upgraded to {pname} Plan!")
                        st.rerun()
                elif pname == "Free" and not is_current:
                    if st.button("Downgrade to Free", key="down_free", use_container_width=True):
                        st.session_state.user_plan = "Free"
                        st.rerun()

    with tab_security:
        col_pw, col_danger = st.columns(2)
        with col_pw:
            with st.form("pw_form"):
                st.markdown('<span class="med-card-title">Change Password</span>',unsafe_allow_html=True)
                cur_pw  = st.text_input("Current Password", type="password")
                new_pw  = st.text_input("New Password", type="password", placeholder="Min 8 characters")
                conf_pw = st.text_input("Confirm New Password", type="password")
                pw_save = st.form_submit_button("Update Password", use_container_width=True)
                if pw_save:
                    if not cur_pw: st.error("Enter your current password.")
                    elif len(new_pw) < 8: st.error("New password must be at least 8 characters.")
                    elif new_pw != conf_pw: st.error("Passwords do not match.")
                    else: st.success("✓ Password updated successfully!")

        with col_danger:
            st.markdown('<span class="med-card-title">Security Settings</span>',unsafe_allow_html=True)
            st.toggle("Two-Factor Authentication (2FA)", value=False, key="2fa_toggle")
            st.toggle("Login Notifications", value=True, key="login_notif")
            st.toggle("Active Sessions Alerts", value=True, key="sess_alert")
            st.markdown("<br>",unsafe_allow_html=True)
            st.markdown('<span class="med-card-title" style="color:#FF4068">Danger Zone</span>',unsafe_allow_html=True)
            st.markdown('<div class="error-banner">⚠️ Deleting your account is permanent and cannot be undone.</div>',unsafe_allow_html=True)
            if st.button("🗑 Request Account Deletion", key="del_account"):
                st.warning("Account deletion request submitted. Our team will contact you within 48 hours to confirm.")


# ═══════════════════════════════════════════════════════════════════════
#  ROUTER
# ═══════════════════════════════════════════════════════════════════════
def route():
    tab = st.session_state.active_tab
    if   tab == "🏠 Dashboard":          page_home()
    elif tab == "📊 CME Tracker":         page_cme()
    elif tab == "📄 ATS CV Builder":      page_cv()
    elif tab == "🪪 License Tracker":     page_license()
    elif tab == "🚨 Emergency Jobs":       page_jobs()
    elif tab == "🎖️ Deployment Readiness": page_readiness()
    elif tab == "🎓 Training & Courses":   page_courses()
    elif tab == "📡 Telemedicine":         page_tele()
    elif tab == "🏥 Talent Pool":          page_talent()
    elif tab == "🧭 Career Services":      page_career()
    elif tab == "🔔 Notifications":        page_notifications()
    elif tab == "⚙️ Settings":             page_settings()
    else:                                  page_home()


# ═══════════════════════════════════════════════════════════════════════
#  MAIN
# ═══════════════════════════════════════════════════════════════════════
def main():
    inject_css()
    init_state()

    if not st.session_state.logged_in:
        page_landing()
    else:
        render_sidebar()
        route()


if __name__ == "__main__":
    main()
