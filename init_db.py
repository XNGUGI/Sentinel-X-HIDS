import sqlite3

conn = sqlite3.connect("hids.db")
cursor = conn.cursor()

# ---------------- USERS ----------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL UNIQUE,
    email TEXT NOT NULL UNIQUE,
    password TEXT NOT NULL,
    role TEXT NOT NULL DEFAULT 'Administrator',
    status TEXT DEFAULT 'Active',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    last_login TIMESTAMP
)
""")

# ---------------- ALERTS ----------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS alerts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    host_id INTEGER,
    alert_type TEXT,
    severity TEXT,
    description TEXT,
    process_name TEXT,
    status TEXT DEFAULT 'Open',
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

# ---------------- HOSTS ----------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS hosts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    hostname TEXT,
    ip TEXT,
    os TEXT,
    cpu REAL,
    memory REAL,
    processes INTEGER,
    last_seen TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

# ---------------- LOGS ----------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    action TEXT,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

# ---------------- PROCESSES ----------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS processes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    process_name TEXT,
    pid INTEGER,
    cpu REAL,
    memory REAL,
    status TEXT
)
""")

# ---------------- NETWORK CONNECTIONS ----------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS network_connections (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ip_address TEXT,
    port INTEGER,
    protocol TEXT,
    status TEXT,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

# ---------------- INCIDENTS ----------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS incidents (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    severity TEXT,
    status TEXT,
    assigned_to TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

# ---------------- REPORTS ----------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS reports (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    report_name TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

# ---------------- THREAT INTELLIGENCE ----------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS threat_intelligence (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ip_address TEXT,
    country TEXT,
    threat TEXT,
    risk TEXT
)
""")

conn.commit()
conn.close()

print("✅ Sentinel-X database created successfully.")