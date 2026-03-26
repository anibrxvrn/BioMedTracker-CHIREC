    BioMedTracker — CHIREC Edition
Prototype dashboard for biomedical equipment management, network integration, and cybersecurity
Developed to demonstrate learning agility and technical understanding for the Coordinateur Biomédical role at CHIREC (Delta site).

    Project Overview
BioMedTracker is a lightweight Streamlit + Python application that simulates real‑world coordination of biomedical equipment within a hospital network.

It was designed to reflect the daily responsibilities of a Coordinateur Biomédical at CHIREC, combining:

Preventive maintenance scheduling
IT/network awareness
Cybersecurity monitoring
Regulatory compliance and traceability
    Motivation
During my interview for CHIREC’s Coordinateur Biomédical position, I learned that the ideal candidate combines:

Biomedical science knowledge
Familiarity with device networks and IT security
Attention to regulatory frameworks (MDR, CE marking)
Although my background is research‑based (BSc & MSc in Biomedical Sciences), I wanted to prove rapid technical learning and cross‑disciplinary initiative.
BioMedTracker – CHIREC Edition is the tangible result: a self‑built, functional prototype connecting biomedical, IT, and safety concepts.

    Main Features
Category	Description	Demonstrates
Maintenance Scheduling	Tracks last and next maintenance dates, highlights “Due Soon” / “Overdue”	Preventive mindset
Multi‑Site Coordination	Supports CHIREC sites (Delta, Ste‑Anne, Braine‑l’Alleud, Edith Cavell)	Organizational scalability
Excel / CSV Export	One‑click downloads for administration or audits	Process automation
Network Integration	Live IP ping test (via ping3) and network‑status indicators	IT collaboration awareness
Cybersecurity Awareness	Tracks last software update, password change, firewall status	Safety & security culture
Regulatory Compliance	CE‑Mark ✓ / ✗, MDR Class, Calibration Cert #	MDR & traceability awareness
User Interface	Color‑coded maintenance status, CHIREC logo branding	Professional Polish
Analytics	Bar charts of devices by site and department	Data‑driven insight
    Technical Stack
Component	Role
Python 3.11+	Core logic
Streamlit	Web‑based interface
Pandas + XlsxWriter	Data handling / Excel export
ping3	Network reachability simulation
datetime/timedelta	Scheduling utilities
Random & Styling	Visual simulation of mixed statuses
