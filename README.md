# 🔐 System Log Analysis

### Windows Security Event Monitoring & Suspicious Activity Analysis

## 📌 Project Overview

System Log Analysis is a cybersecurity project that analyses Windows Security Event Logs to identify unusual system activities, monitor authentication events, and highlight potentially suspicious behaviour.

The project uses Python for log analysis and Streamlit for interactive data visualisation.

## 🎯 Objectives

- Analyse Windows Security Event Logs.
- Identify and classify security-related events.
- Monitor successful and failed login attempts.
- Examine credential access and privilege-related activities.
- Visualise event distributions and timelines.
- Generate security recommendations.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Streamlit
- Plotly
- Windows Event Viewer
- Ubuntu (WSL)
- Visual Studio Code

## 📊 Event IDs Analysed

| Event ID | Description |
|---|---|
| 5379 | Credential Manager Access |
| 4798 | User Group Enumeration |
| 5382 | Credential Vault Access |
| 4799 | Local Group Enumeration |
| 4672 | Special Privileges Assigned |
| 4624 | Successful Login |

## 📁 Project Structure

```text
System_Log_Analysis/
│
├── dashboard/
├── data/
├── reports/
├── src/
│   └── log_analyzer.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/jivishacodes-13/System_Log_Anomaly_Analysis.git
```

Navigate into the project:

```bash
cd System_Log_Anomaly_Analysis
```

Create a virtual environment:

```bash
python3 -m venv venv
```

Activate it:

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## ▶️ Running the Project

Run the Python log analyser:

```bash
python src/log_analyzer.py
```

Launch the Streamlit dashboard using the dashboard entry-point file.

## 📈 Project Results

The analysed sample contained:

- Total Events: 156
- Unique Event IDs: 6
- Successful Logins: 2
- Failed Logins: 0
- Credential Access Events: 83
- Special Privilege Events: 3

## 🔒 Security Note

The project uses a sample of Windows Security Event Logs. Raw logs and personally identifiable information are excluded from the public repository.

## 🌐 Live Demo

[Click here to view the System Log Analysis Dashboard](https://system-log-analysis-jivisha.streamlit.app/)

## 👩‍💻 Author

Jivisha Gupta

B.Tech – Computer Science and Engineering (AI & ML)

ABES Engineering College