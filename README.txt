================================================================================
STUDENT SUCCESS INTELLIGENCE SYSTEM - SETUP & RUN INSTRUCTIONS
================================================================================

PROJECT OVERVIEW:
A comprehensive Streamlit-based student analytics dashboard for institutional,
advisor, and student-level insights with risk tracking and intervention management.

================================================================================
PREREQUISITES
================================================================================

1. Python 3.8+ installed
   → Check: python --version

2. Git (optional, for version control)

================================================================================
INSTALLATION STEPS
================================================================================

Step 1: Navigate to Project Directory
────────────────────────────────────────
cd "D:\TASKS 2025\SAI & LOKESH MRP_ GROUP 2\Student Dashboard Mobile App (Community)\Student_Success_Intelligence_System"

Step 2: Create Virtual Environment (Recommended)
────────────────────────────────────────────────
On Windows PowerShell:
  python -m venv venv
  .\venv\Scripts\Activate.ps1

On Windows Command Prompt:
  python -m venv venv
  venv\Scripts\activate.bat

Step 3: Install Dependencies
────────────────────────────
pip install -r requirements.txt

This installs:
  - Streamlit (1.28+) - Web framework
  - Pandas (2.0+) - Data manipulation
  - Plotly (5.14+) - Interactive charts
  - NumPy (1.24+) - Numerical computing

================================================================================
RUNNING THE APPLICATION
================================================================================

Method 1: Run Streamlit App (Recommended)
──────────────────────────────────────────
streamlit run app.py

The dashboard will open at: http://localhost:8501

Method 2: Custom Configuration
───────────────────────────────
streamlit run app.py --logger.level=debug

================================================================================
PROJECT STRUCTURE
================================================================================

Student_Success_Intelligence_System/
├── app.py                              # Main Streamlit entrypoint
├── requirements.txt                    # Python dependencies
├── README.txt                          # This file
├── pages/
│   ├── __init__.py                     # Package init
│   ├── institutional_dashboard.py      # Homepage with KPIs & charts
│   ├── advisor_dashboard.py            # Advisor view with student search
│   ├── student_detail.py               # Student profile & interventions
│   └── alerts.py                       # Alerts page (future)
├── data/
│   ├── student_performance_dataset.csv # Student data CSV
│   ├── student_success_master_dataset.csv
│   ├── users.db                        # SQLite user database
│   └── alerts.db                       # Alerts database
└── venv/                               # Virtual environment (local)

================================================================================
DASHBOARD PAGES
================================================================================

1. INSTITUTIONAL DASHBOARD (Home)
   ├─ 4 KPI Cards: Total Students, At-Risk, Avg GPA, Financial Risk
   ├─ Sidebar Filters: Department, Program, Risk Level, Graduation Year
   ├─ Charts:
   │  ├─ Retention Trend (5-year line chart)
   │  ├─ Risk Factor by Department (bar chart)
   │  └─ Risk Level Distribution (pie chart)
   └─ Navigation: → Advisor Dashboard

2. ADVISOR DASHBOARD
   ├─ Search: By student name or ID
   ├─ Filters: Risk Level (All/High/Medium/Low)
   ├─ Quick Stats: Total Assigned, High/Medium/Low Risk counts
   ├─ Risk Alerts: Top 5 at-risk students
   ├─ Student Cards:
   │  ├─ Risk badge, name, ID, major, year
   │  ├─ GPA, attendance %, financial status, risk score
   │  └─ View button → Student Detail
   └─ Generate Report button

3. STUDENT DETAIL VIEW
   ├─ Student header: Name, ID, major, advisor, GPA
   ├─ Tab 1: Academic Performance
   │  ├─ Current GPA, credits, academic status
   │  ├─ GPA trend chart (6 semesters)
   │  └─ Current courses table
   ├─ Tab 2: Attendance & Engagement
   │  ├─ Attendance %, engagement score
   │  ├─ Attendance by course chart
   │  └─ Recent engagement activities
   ├─ Tab 3: Financial Overview
   │  ├─ Outstanding balance, aid status
   │  ├─ Payment history table
   │  └─ Funding sources table
   ├─ Tab 4: Intervention History
   │  ├─ Existing interventions
   │  └─ Form to add new intervention
   └─ Back button → Advisor Dashboard

4. REPORTS (Coming Soon)

5. ALERTS (Coming Soon)

================================================================================
DATA CSV FORMAT
================================================================================

Required columns in student_performance_dataset.csv:
  - student_id: Unique identifier (e.g., "S001")
  - name: Full name (e.g., "John Smith")
  - major: Field of study (e.g., "Engineering")
  - department: Department (e.g., "Engineering")
  - gpa: Grade Point Average (e.g., 3.2)
  - year: Academic year (e.g., "Junior")
  - graduation_year: Expected graduation year (e.g., 2025)
  - credits: Credits completed (e.g., 78)

Example CSV format:
student_id,name,major,department,gpa,year,graduation_year,credits
S001,John Smith,Engineering,Engineering,2.1,Junior,2025,78
S002,Emily Davis,Business,Business,2.4,Sophomore,2026,65

================================================================================
TROUBLESHOOTING
================================================================================

Issue 1: "ModuleNotFoundError: No module named 'streamlit'"
──────────────────────────────────────────────────────────
Solution: Install dependencies
  pip install -r requirements.txt

Issue 2: "Port 8501 already in use"
──────────────────────────────────
Solution: Run on different port
  streamlit run app.py --server.port 8502

Issue 3: "CSV file not found"
────────────────────────────
Solution: The app will use mock data. To use custom data:
  1. Place CSV in: data/student_performance_dataset.csv
  2. Restart the app

Issue 4: Python version error
────────────────────────────
Solution: Ensure Python 3.8 or higher
  python --version
  If outdated, download from python.org

Issue 5: Virtual environment activation fails (PowerShell)
──────────────────────────────────────────────────────────
Solution A: Use Command Prompt instead
  cmd
  venv\Scripts\activate.bat
  streamlit run app.py

Solution B: Temporarily bypass execution policy
  Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass -Force
  .\venv\Scripts\Activate.ps1

Solution C: Use npm.cmd (if npm installed)
  npm.cmd run dev  (if configured in package.json)

================================================================================
FEATURES
================================================================================

✅ Multi-page navigation (Institutional → Advisor → Student Detail)
✅ Interactive Plotly charts (line, bar, pie)
✅ Search and filter students by name, ID, risk level
✅ KPI dashboard with key metrics
✅ Student risk scoring and alerts
✅ Intervention tracking (session-based, ephemeral)
✅ Mock data fallback (app works without CSV)
✅ Navy blue + gold theme
✅ Responsive design
✅ Session state for navigation and data

⏳ Coming Soon:
  - Persistent intervention storage (database)
  - User authentication
  - CSV export/download
  - Email alerts
  - Advanced reporting
  - Real retention data
  - Student goal tracking

================================================================================
PERFORMANCE TIPS
================================================================================

1. Clear browser cache if charts don't update
   Ctrl+Shift+Delete

2. Restart app after CSV updates
   Ctrl+C in terminal, then: streamlit run app.py

3. Check data size for large datasets
   Current mock data: 8 students (instant load)

4. Use filters to reduce chart rendering time

================================================================================
SUPPORT & DOCUMENTATION
================================================================================

Streamlit Docs: https://docs.streamlit.io
Plotly Docs: https://plotly.com/python/
Pandas Docs: https://pandas.pydata.org/docs/

================================================================================
LICENSE & ATTRIBUTION
================================================================================

Built with:
  - Streamlit (Apache 2.0 License)
  - Plotly (MIT License)
  - Pandas (BSD 3-Clause License)

================================================================================
VERSION HISTORY
================================================================================

v1.0.0 (Current) - 2025-02-XX
  ✅ Institutional Dashboard with KPIs and charts
  ✅ Advisor Dashboard with search and filters
  ✅ Student Detail View with tabs and interventions
  ✅ Mock data fallback
  ✅ Navy blue + gold theme

================================================================================
