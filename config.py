import os

class Config:

    SECRET_KEY = os.environ.get(
        "SECRET_KEY",
        "SentinelX@2026SecureKey"
    )

    DATABASE = "hids.db"

    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"

    MAX_LOGIN_ATTEMPTS = 5

    SCAN_INTERVAL = 10

    ALERT_EMAIL = "admin@sentinelx.com"

    APP_NAME = "Sentinel-X"

    VERSION = "2.0"

    COMPANY = "Sentinel-X Security"

    DEBUG = True