import streamlit as st
import sqlite3
import random

# ---------- DATABASE ----------
conn = sqlite3.connect("smartcity.db", check_same_thread=False)
c = conn.cursor()

# ---------- TABLES ----------
c.execute("CREATE TABLE IF NOT EXISTS traffic(id INTEGER PRIMARY KEY, location TEXT, status TEXT)")
c.execute("CREATE TABLE IF NOT EXISTS utilities(id INTEGER PRIMARY KEY, service TEXT, condition TEXT)")
c.execute("CREATE TABLE IF NOT EXISTS complaints(id INTEGER PRIMARY KEY, citizen TEXT, issue TEXT, status TEXT)")
c.execute("CREATE TABLE IF NOT EXISTS sensors(id INTEGER PRIMARY KEY, area TEXT, type TEXT)")
c.execute("CREATE TABLE IF NOT EXISTS alerts(id INTEGER PRIMARY KEY, system TEXT, level TEXT)")
conn.commit()

# ---------- TITLE ----------
st.title("🌆 Smart City IT Infrastructure Management System")

menu = [
    "Traffic Management",
    "Utility Services",
    "Citizen Complaints",
    "IoT Sensor Management",
    "Emergency Alerts",
    "City Infrastructure Monitoring"
]

choice = st.sidebar.selectbox("Select Module", menu)

# ================= TRAFFIC MANAGEMENT =================
if choice == "Traffic Management":
    st.header("🚦 Traffic Control System")

    location = st.text_input("Traffic Location")

    if st.button("Add Traffic Point"):
        c.execute("INSERT INTO traffic(location,status) VALUES(?,?)",
                  (location,"Normal"))
        conn.commit()
        st.success("Traffic Point Added")

    tid = st.number_input("Traffic ID", min_value=1, step=1, format="%d")
    status = st.selectbox("Traffic Status",["Normal","Heavy","Closed"])

    if st.button("Update Traffic"):
        c.execute("UPDATE traffic SET status=? WHERE id=?",(status,tid))
        conn.commit()
        st.success("Traffic Updated")

    data = c.execute("SELECT * FROM traffic").fetchall()
    st.table(data)

# ================= UTILITY SERVICES =================
elif choice == "Utility Services":
    st.header("💡 Utility Service Management")

    service = st.selectbox("Service Type",["Electricity","Water","Internet","Waste Management"])
    condition = st.selectbox("Condition",["Working","Maintenance","Outage"])

    if st.button("Add Service Status"):
        c.execute("INSERT INTO utilities(service,condition) VALUES(?,?)",
                  (service,condition))
        conn.commit()
        st.success("Service Updated")

    data = c.execute("SELECT * FROM utilities").fetchall()
    st.table(data)

# ================= CITIZEN COMPLAINTS =================
elif choice == "Citizen Complaints":
    st.header("📢 Citizen Complaint Portal")

    citizen = st.text_input("Citizen Name")
    issue = st.text_input("Complaint")

    if st.button("Register Complaint"):
        c.execute("INSERT INTO complaints(citizen,issue,status) VALUES(?,?,?)",
                  (citizen,issue,"Open"))
        conn.commit()
        st.success("Complaint Registered")

    cid = st.number_input("Complaint ID", min_value=1, step=1, format="%d")
    update = st.selectbox("Update Status",["Open","In Progress","Resolved"])

    if st.button("Update Complaint"):
        c.execute("UPDATE complaints SET status=? WHERE id=?",(update,cid))
        conn.commit()
        st.success("Complaint Updated")

    data = c.execute("SELECT * FROM complaints").fetchall()
    st.table(data)

# ================= IoT SENSOR MANAGEMENT =================
elif choice == "IoT Sensor Management":
    st.header("📡 IoT Sensor Monitoring")

    area = st.text_input("Area Name")
    sensor = st.selectbox("Sensor Type",["Air Quality","Temperature","Water Level","Noise"])

    if st.button("Add Sensor"):
        c.execute("INSERT INTO sensors(area,type) VALUES(?,?)",(area,sensor))
        conn.commit()
        st.success("Sensor Added")

    data = c.execute("SELECT * FROM sensors").fetchall()
    st.table(data)

# ================= EMERGENCY ALERTS =================
elif choice == "Emergency Alerts":
    st.header("🚨 Emergency Alert System")

    system = st.text_input("System Name")
    level = st.selectbox("Alert Level",["Low","Medium","High","Critical"])

    if st.button("Generate Alert"):
        c.execute("INSERT INTO alerts(system,level) VALUES(?,?)",(system,level))
        conn.commit()
        st.warning("Emergency Alert Created")

    data = c.execute("SELECT * FROM alerts").fetchall()
    st.table(data)

# ================= INFRASTRUCTURE MONITORING =================
elif choice == "City Infrastructure Monitoring":
    st.header("🖥️ Smart City Infrastructure Health")

    cpu = random.randint(20,95)
    network = random.randint(20,95)
    power = random.choice(["Stable","Fluctuating"])

    st.write("Server CPU Usage:", cpu,"%")
    st.write("Network Load:", network,"%")
    st.write("Power Grid:", power)

    if cpu > 85 or network > 85 or power == "Fluctuating":
        st.error("⚠️ Infrastructure Risk Detected")
    else:
        st.success("✅ City Systems Operating Normally")