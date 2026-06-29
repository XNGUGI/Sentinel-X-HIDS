from flask import Flask, render_template, request, redirect, session
from auth import register_user, login_user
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
    alerts = detect_attacks()

    # Network Detection
    network_alerts = detect_network_attacks()

    # Merge both alert lists
    alerts.extend(network_alerts)
    logs = get_logs()

    return render_template(
        "dashboard.html",
        username=session["username"],
        system=system,
        processes=processes,
        connections=connections,
        alerts=alerts,
        logs=logs
    )


# ---------- NEW CODE STARTS HERE ----------

@app.route("/processes")
def processes():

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

    process_alerts = detect_attacks()
    network_alerts = detect_network_attacks()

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



if __name__ == "__main__":
    app.run(debug=True)