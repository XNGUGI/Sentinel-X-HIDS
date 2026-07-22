from flask import Flask, render_template, request, redirect, session
from auth import (
    register_user,
    login_user,
    login_required,
    role_required
)
from monitor import get_system_info, get_running_processes
from detector import detect_attacks
from network_monitor import get_network_connections
from network_detector import detect_network_attacks

app = Flask(__name__)
app.secret_key = "hids_secret_key"
def get_logs():

    try:

        with open("system_logs.txt", "r") as file:

            logs = file.readlines()

            return logs[-15:]

    except FileNotFoundError:

        return []


@app.route("/")
def home():
    return redirect("/login")


@app.route("/signup", methods=["GET", "POST"])
def signup():

    if request.method == "POST":

        username = request.form["username"]
        email = request.form["email"]
        password = request.form["password"]

        if register_user(username, email, password):
            return redirect("/login")

        return "Username or Email already exists."

    return render_template("signup.html")


@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        user = login_user(username, password)

        if user:
            session["username"] = user["username"]
            session["email"] = user["email"]

            return redirect("/dashboard")

        return "Invalid username or password."

    return render_template("login.html")


@app.route("/dashboard")
def dashboard():

    if "username" not in session:
        return redirect("/login")

    # System Information
    system = get_system_info()

    # Running Processes
    processes = get_running_processes()[:10]

    # Live Network Connections
    connections = get_network_connections()[:10]

    # Local Process Detection
    alerts = detect_attacks() or []
    # Network Detection
    network_alerts = detect_network_attacks() or []

    # Merge both alert lists
    alerts.extend(network_alerts)

    # Calculate Threat Level
    alert_count = len(alerts)

    if alert_count == 0:
        threat_level = "LOW"
    elif alert_count <= 3:
        threat_level = "MEDIUM"
    elif alert_count <= 6:
        threat_level = "HIGH"
    else:
        threat_level = "CRITICAL"

    # Load logs
    logs = get_logs()

    return render_template(
        "dashboard.html",
        username=session["username"],
        system=system,
        processes=processes,
        connections=connections,
        alerts=alerts,
        logs=logs,
        threat_level=threat_level
    )

    if "username" not in session:
        return redirect("/login")

    processes = get_running_processes()

    return render_template(
        "processes.html",
        username=session["username"],
        processes=processes
    )
@app.route("/network")
def network():

    if "username" not in session:
        return redirect("/login")

    connections = get_network_connections()

    return render_template(
        "network.html",
        username=session["username"],
        connections=connections
    )
@app.route("/alerts")
def alerts():

    if "username" not in session:
        return redirect("/login")

    process_alerts = detect_attacks() or []
    network_alerts = detect_network_attacks() or []

    process_alerts.extend(network_alerts)

    return render_template(
        "alerts.html",
        username=session["username"],
        alerts=process_alerts
    )
@app.route("/logs")
def logs():

    if "username" not in session:
        return redirect("/login")

    from database import get_connection

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM logs
        ORDER BY timestamp DESC
    """)

    logs = cursor.fetchall()

    conn.close()

    return render_template(
        "logs.html",
        username=session["username"],
        logs=logs
    )
@app.route("/forensics")
def forensics():

    if "username" not in session:
        return redirect("/login")

    return render_template(
        "forensics.html",
        username=session["username"]
    )


@app.route("/reports")
def reports():

    if "username" not in session:
        return redirect("/login")

    return render_template(
        "reports.html",
        username=session["username"]
    )


@app.route("/settings")
def settings():

    if "username" not in session:
        return redirect("/login")

    return render_template(
        "settings.html",
        username=session["username"]
    )

# ---------- NEW CODE ENDS HERE ----------
@app.route("/scan")
def scan():

    if "username" not in session:
        return redirect("/login")

    # Run both detectors
    detect_attacks()
    detect_network_attacks()

    # Return to dashboard
    return redirect("/dashboard")

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")


@app.route("/delete_user/<int:id>")
def delete_user(id):

    if "username" not in session:
        return redirect("/login")

    from database import get_connection

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM users WHERE id = ?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect("/users")
@app.route("/hosts")
def hosts():

    if "username" not in session:
        return redirect("/login")

    hosts = [
        {
            "hostname": "Finance-PC",
            "ip": "192.168.1.10",
            "os": "Windows 11",
            "status": "Online",
            "risk": "5%"
        },
        {
            "hostname": "Server-01",
            "ip": "192.168.1.20",
            "os": "Ubuntu 24.04",
            "status": "Online",
            "risk": "15%"
        },
        {
            "hostname": "ICT-LAB-03",
            "ip": "192.168.1.35",
            "os": "Windows 10",
            "status": "Warning",
            "risk": "48%"
        }
    ]

    return render_template(
        "hosts.html",
        username=session["username"],
        hosts=hosts
    )

@app.route("/threat-intelligence")
def threat_intelligence():

    if "username" not in session:
        return redirect("/login")

    threat_feed = [

        {
            "ip":"185.220.101.1",
            "country":"Germany",
            "threat":"Tor Exit Node",
            "risk":"High"
        },

        {
            "ip":"45.95.147.10",
            "country":"Russia",
            "threat":"Port Scanner",
            "risk":"Critical"
        },

        {
            "ip":"103.21.244.0",
            "country":"India",
            "threat":"Brute Force",
            "risk":"Medium"
        },

        {
            "ip":"41.89.64.12",
            "country":"Kenya",
            "threat":"Unknown Activity",
            "risk":"Low"
        }

    ]

    return render_template(
        "threat_intelligence.html",
        username=session["username"],
        threats=threat_feed
    )
from flask import jsonify

@app.route("/api/heartbeat", methods=["POST"])
def heartbeat():

    data = request.json

    from database import get_connection

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO hosts
        (hostname, ip, os, cpu, memory, processes)

        VALUES (?,?,?,?,?,?)
    """, (

        data["hostname"],
        data["ip"],
        data["os"],
        data["cpu"],
        data["memory"],
        data["processes"]

    ))

    conn.commit()
    conn.close()

    return jsonify({"status": "received"})
@app.route("/database")
def database():

    if "username" not in session:
        return redirect("/login")

    from database import get_connection

    conn = get_connection()
    cursor = conn.cursor()

    # Users
    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()

    # Alerts
    cursor.execute("SELECT * FROM alerts ORDER BY timestamp DESC")
    alerts = cursor.fetchall()

    conn.close()

    return render_template(
        "database.html",
        username=session["username"],
        users=users,
        alerts=alerts
    )
@app.route("/users")
def users():

    if "username" not in session:
        return redirect("/login")

    from database import get_connection

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM users
        ORDER BY id ASC
    """)

    users = cursor.fetchall()

    conn.close()

    return render_template(
        "users.html",
        username=session["username"],
        users=users
    )

if __name__ == "__main__":
    app.run(debug=True)