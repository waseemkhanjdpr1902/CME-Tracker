# ⚕️ MedGlobal — Global Career Platform for Healthcare Professionals

A fully functional Streamlit web application covering all 9 healthcare career modules.

## 🚀 Deploy on Streamlit Cloud (Free)

### Step 1 — Push to GitHub
```bash
git init
git add .
git commit -m "Initial MedGlobal deployment"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/medglobal.git
git push -u origin main
```

### Step 2 — Deploy on Streamlit Cloud
1. Go to **https://share.streamlit.io**
2. Sign in with your GitHub account
3. Click **"New app"**
4. Select your repo: `YOUR_USERNAME/medglobal`
5. Main file path: `app.py`
6. Click **"Deploy!"**

Your app will be live at: `https://YOUR_USERNAME-medglobal-app.streamlit.app`

---

## 🏃 Run Locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

Open **http://localhost:8501** in your browser.

---

## 📁 File Structure

```
medglobal/
├── app.py                    # Main application (all modules)
├── requirements.txt          # Python dependencies
├── README.md                 # This file
└── .streamlit/
    └── config.toml           # Dark theme configuration
```

---

## ✨ Platform Modules

| # | Module | Features |
|---|--------|----------|
| 1 | 📊 CME Tracker | Log credits, multi-board compliance, donut chart progress |
| 2 | 📄 ATS CV Builder | Build CV, live preview, download, ATS scoring with charts |
| 3 | 🪪 License Tracker | Add/remove licenses, expiry alerts, status donut chart |
| 4 | 🚨 Emergency Job Board | Filter 10+ live jobs, apply functionality, live stats |
| 5 | 🎖️ Deployment Readiness | Checklist, readiness gauge, WHO/MSF/IFRC apply |
| 6 | 🎓 Training & Courses | 9 accredited courses, enrol, filter by board/specialty |
| 7 | 📡 Telemedicine | Availability settings, platform connections, earnings |
| 8 | 🏥 Talent Pool | 12 professionals, search/filter, connect |
| 9 | 🧭 Career Services | Advisory booking, mock interviews, coach profiles |
| + | 🔔 Notifications | Real-time alerts, read/unread, preferences |
| + | ⚙️ Settings | Profile, plan upgrade/downgrade, password, security |

---

## 🔐 Authentication
- Demo login: enter any email and password (no backend required)
- Session state manages all data within the browser session
- All user data resets on page refresh (stateless demo)

---

## 💎 Subscription Plans (Simulated)
- **Free** — Core tools
- **Professional** — ₹299/month
- **Growth** — ₹799/month  
- **Elite** — ₹1,499/month

Plan upgrades are fully functional within the Settings tab.

---

## 🛠 Tech Stack
- **Frontend**: Streamlit 1.32+
- **Charts**: Plotly 5.18+
- **Data**: Pandas 2.1+
- **Styling**: Custom CSS injected via `st.markdown`

