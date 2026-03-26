import streamlit as st
import pandas as pd
import random
import io
from datetime import datetime, timedelta
from ping3 import ping  # pip install ping3

# ---------------------------------------------------
# CONFIGURATION
# ---------------------------------------------------
FILENAME = "devices_chirec.csv"
SITES = ["Delta", "Ste-Anne", "Braine-l’Alleud", "Edith Cavell"]

# ---------------------------------------------------
# DATA HANDLING
# ---------------------------------------------------
def load_data():
    try:
        df = pd.read_csv(FILENAME)
    except FileNotFoundError:
        df = pd.DataFrame(columns=[
            "DeviceName", "Model", "SerialNumber", "Site", "Department",
            "RiskClass", "LastMaintenance", "MaintenanceIntervalDays",
            "IPAddress", "LastSoftwareUpdate", "PasswordLastChange",
            "FirewallEnabled", "CE_Mark", "MDR_Class", "CalibrationCert"
        ])
    return df

def save_data(df):
    df.to_csv(FILENAME, index=False)

# Maintenance scheduling logic
def update_maintenance(df):
    if df.empty:
        return df
    df["LastMaintenance"] = pd.to_datetime(df["LastMaintenance"], errors="coerce")
    df["NextMaintenance"] = df["LastMaintenance"] + pd.to_timedelta(df["MaintenanceIntervalDays"], unit="D")

    today = datetime.today().date()
    df["DaysToNext"] = (df["NextMaintenance"].dt.date - today).apply(lambda x: x.days)
    def compute_status(days):
        if pd.isna(days):
            return "❔ Unknown"
        if days > 30:
            return "✅ OK"
        elif 0 < days <= 30:
            return "🟡 Due Soon"
        else:
            return "⚠️ Overdue"
    df["Status"] = df["DaysToNext"].apply(compute_status)
    return df


# True (simulated) ping test
def network_status(ip):
    try:
        delay = ping(ip, timeout=1)
        if delay is None:
            return "🔴 Offline"
        elif delay < 0.1:
            return "🟢 Online"
        else:
            return "🟡 Slow"
    except Exception:
        return "🔴 Offline"


def cybersecurity_status(last_update):
    if not pd.notnull(last_update):
        return "⚠️ Unknown"
    days = (datetime.today().date() - pd.to_datetime(last_update).date()).days
    if days < 180:
        return "🟢 Up-to-date"
    elif days < 365:
        return "🟡 Outdated"
    else:
        return "🔴 Vulnerable"


# ---------------------------------------------------
# STREAMLIT APP
# ---------------------------------------------------
def app():
    st.image("chirec_logo.png", width=200)
    st.title("🔧 BioMedTracker – CHIREC Edition")
    st.markdown("""
    ### 🏥 Coordinateur Biomédical – CHIREC (Delta)
    Prototype dashboard simulating preventive maintenance tracking, network connectivity,
    cybersecurity awareness, and regulatory compliance for biomedical devices.
    """)

    df = load_data()
    df = update_maintenance(df)

    if not df.empty:
        df["NetworkStatus"] = df["IPAddress"].apply(network_status)
        df["CyberSecurity"] = df["LastSoftwareUpdate"].apply(cybersecurity_status)

    # ---------------------------------------------------
    # SIDEBAR FILTERS
    # ---------------------------------------------------
    st.sidebar.header("Filters")
    selected_site = st.sidebar.selectbox("Site", ["All"] + SITES)
    if selected_site != "All" and not df.empty:
        df = df[df["Site"] == selected_site]

    selected_status = st.sidebar.radio("Maintenance Status", ["All", "✅ OK", "🟡 Due Soon", "⚠️ Overdue"])
    if selected_status != "All" and not df.empty:
        df = df[df["Status"] == selected_status]

    # ---------------------------------------------------
    # KPI SUMMARY
    # ---------------------------------------------------
    st.subheader("📊 Key Indicators")
    total = len(df)
    overdue = len(df[df["Status"] == "⚠️ Overdue"])
    due_soon = len(df[df["Status"] == "🟡 Due Soon"])
    online = len(df[df["NetworkStatus"] == "🟢 Online"]) if "NetworkStatus" in df else 0
    vulnerable = len(df[df["CyberSecurity"] == "🔴 Vulnerable"]) if "CyberSecurity" in df else 0

    c1, c2, c3, c4, c5 = st.columns(5)
    c1.metric("Total Devices", total)
    c2.metric("Overdue", overdue)
    c3.metric("Due Soon", due_soon)
    c4.metric("Online Devices", online)
    c5.metric("Vulnerable Devices", vulnerable)

    # ---------------------------------------------------
    # DEVICE INVENTORY TABLE
    # ---------------------------------------------------
    st.subheader("📋 Device Inventory")

    def color_rows(val):
        if "Overdue" in str(val):
            return "background-color:#ffcccc"
        elif "Due Soon" in str(val):
            return "background-color:#fff3cd"
        else:
            return ""
    if not df.empty:
        styled = df.style.applymap(color_rows, subset=["Status"])
        st.dataframe(styled, use_container_width=True)
    else:
        st.info("No devices found. Add some below!")

    # ---------------------------------------------------
    # ADD NEW DEVICE FORM
    # ---------------------------------------------------
    st.subheader("➕ Register New Device")
    with st.form("add_device"):
        col1, col2, col3 = st.columns(3)
        with col1:
            name = st.text_input("Device name")
            model = st.text_input("Model")
            serial = st.text_input("Serial number")
        with col2:
            site = st.selectbox("Site", SITES)
            dept = st.text_input("Department")
            risk = st.selectbox("Risk Class", ["I", "IIa", "IIb", "III"])
        with col3:
            ce = st.selectbox("CE Marked", ["Yes", "No"])
            mdr = st.selectbox("MDR Class", ["I", "IIa", "IIb", "III"])
            calib = st.text_input("Calibration Certificate #")

        col4, col5, col6 = st.columns(3)
        with col4:
            last_maint = st.date_input("Last maintenance", datetime.today())
            interval = st.number_input("Maintenance interval (days)", 30, 730, 180)
        with col5:
            ip = st.text_input("IP address", f"192.168.{random.randint(0,255)}.{random.randint(1,254)}")
            last_update = st.date_input("Last software update", datetime.today() - timedelta(days=random.randint(0,400)))
        with col6:
            pwd_change = st.date_input("Last password change", datetime.today() - timedelta(days=random.randint(0,365)))
            firewall = st.checkbox("Firewall enabled", value=True)

        submitted = st.form_submit_button("Add Device")

        if submitted:
            new = pd.DataFrame([{
                "DeviceName": name, "Model": model, "SerialNumber": serial, "Site": site,
                "Department": dept, "RiskClass": risk, "CE_Mark": ce, "MDR_Class": mdr,
                "CalibrationCert": calib, "LastMaintenance": last_maint,
                "MaintenanceIntervalDays": interval, "IPAddress": ip,
                "LastSoftwareUpdate": last_update, "PasswordLastChange": pwd_change,
                "FirewallEnabled": firewall
            }])
            df = pd.concat([df, new], ignore_index=True)
            df = update_maintenance(df)
            df["NetworkStatus"] = df["IPAddress"].apply(network_status)
            df["CyberSecurity"] = df["LastSoftwareUpdate"].apply(cybersecurity_status)
            save_data(df)
            st.success(f"✅ Device '{name}' added.")

    # ---------------------------------------------------
    # EXPORTS
    # ---------------------------------------------------
    if not df.empty:
        csv = df.to_csv(index=False).encode("utf-8")
        st.download_button("💾 Export CSV", csv, "chirec_biomedtracker.csv", "text/csv")
        with io.BytesIO() as buffer:
            with pd.ExcelWriter(buffer, engine="xlsxwriter") as writer:
                df.to_excel(writer, index=False, sheet_name="Devices")
            st.download_button(
                "⬇️ Export Excel (.xlsx)",
                buffer.getvalue(),
                file_name="chirec_biomedtracker.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
            )

    # ---------------------------------------------------
    # SUMMARY CHARTS
    # ---------------------------------------------------
    if not df.empty:
        st.subheader("📍 Devices by Site")
        st.bar_chart(df["Site"].value_counts())

        st.subheader("🏢 Devices by Department")
        st.bar_chart(df["Department"].value_counts())


if __name__ == "__main__":
    app()
