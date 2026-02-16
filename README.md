# 🛡️ MITM Detection Tool (MITM-SHIELD)

MITM-SHIELD is an advanced **Man-in-the-Middle (MITM) Detection Tool** that captures live network traffic using **Wireshark TShark**, detects suspicious MITM behavior using **rule-based detection + ML anomaly scoring**, and stores results in a **SQLite database** with an interactive dashboard UI.

---

## ✅ Features

- ✅ **Live Packet Capture** using **Wireshark (TShark)**
- ✅ **MITM Detection Rules**
  - ARP Spoofing suspicion (same IP mapped to multiple MACs)
  - Suspicious network behavior indicators
- ✅ **Machine Learning Anomaly Detection**
  - IsolationForest anomaly scoring
  - Risk label: Normal / Anomaly
- ✅ **SQLite Database Logging**
  - Packets logs
  - Alerts history
  - ML prediction history
  - Sessions tracking
- ✅ **Interactive Dashboard UI**
  - Dashboard stats
  - Live capture trigger
  - Alerts viewer
  - ML analysis viewer
  - Reports summary

---

## 🧱 Project Structure

```
MITM-Detection-Tool/
│
├── backend/
│   ├── app/
│   │   ├── routes/
│   │   ├── services/
│   │   ├── database/
│   │   ├── models/
│   │   ├── config.py
│   │   ├── utils.py
│   │   └── __init__.py
│   │
│   ├── run.py
│   ├── requirements.txt
│   └── README.md
│
├── frontend/
│   ├── src/
│   │   ├── pages/
│   │   ├── js/
│   │   ├── css/
│   │   └── components/
│   │
│   └── public/
│
└── README.md
```

---

## ✅ Requirements

### 🔹 OS
- Windows 10 / 11 (Recommended)

### 🔹 Tools
- ✅ **Python 3.10+**
- ✅ **Wireshark (with Tshark enabled)**
- ✅ **Npcap Driver**

### 🔹 Python Modules
Installed automatically via `requirements.txt`

---

## ⚙️ Installation & Setup (Windows)

### ✅ 1) Install Wireshark + Tshark
You must have Tshark working:

```powershell
tshark -v
```

If Tshark is not found, install Wireshark via:

```powershell
winget install --id WiresharkFoundation.Wireshark -e
```

---

### ✅ 2) Check Wi-Fi Interface Index
List interfaces:

```powershell
tshark -D
```

Example output:
```
5. \Device\NPF_{...} (Wi-Fi)
```

✅ For Harsh's system the interface was:
**Interface Index = 5 (Wi-Fi)**

---

## 🚀 Run the Backend (Flask API)

### ✅ 1) Setup Virtual Environment
```powershell
cd backend
python -m venv venv
venv\Scripts\activate
```

### ✅ 2) Install Dependencies
```powershell
pip install -r requirements.txt
```

### ✅ 3) Start Backend
```powershell
python run.py
```

Backend runs on:
```
http://127.0.0.1:5000
```

---

## 🖥️ Run the Frontend (Dashboard UI)

### ✅ Option 1 (Recommended): VS Code Live Server
1. Install **Live Server extension**
2. Open:
   `frontend/src/pages/dashboard.html`
3. Right click → **Open with Live Server**

---

## ✅ API Endpoints (Backend)

| Endpoint | Method | Purpose |
|---------|--------|---------|
| `/api/dashboard` | GET | Dashboard stats |
| `/api/capture/start` | POST | Start packet capture |
| `/api/alerts` | GET | Fetch alerts |
| `/api/ml/history` | GET | ML prediction history |
| `/api/reports/summary` | GET | Report summary |
| `/api/packets` | GET | Packet logs |

---

## 🧪 How to Use

1. Start backend:
   ```powershell
   python run.py
   ```
2. Open frontend dashboard page
3. Go to **Live Capture**
4. Click **Start Capture**
5. Check:
   ✅ Alerts Page  
   ✅ Packets Viewer  
   ✅ ML Analysis  
   ✅ Reports  

---

## 🔐 Default Capture Settings

Recommended settings:

- **Interface Index:** `5` *(Wi-Fi)*
- **Packet Limit:** `200`
- **Duration:** `15 sec`

---

## 📌 Future Enhancements

- ✅ Real-time packet streaming (WebSockets)
- ✅ More MITM detection rules (DNS Spoofing, SSL Strip detection)
- ✅ PDF report export
- ✅ User login and role-based access
- ✅ Risk scoring charts

---

## 👨‍💻 Author
**Harsh Kaushal**

---

## ⭐ Support
If you like this project, star ⭐ the repo and feel free to contribute!
