from werkzeug.security import generate_password_hash, check_password_hash
from database import get_connection


def register_user(username, email, password):
    """
    Register a new user.
    Returns True if successful, False if username or email already exists.
    """

    conn = get_connection()
    cursor = conn.cursor()

    # Check if username or email already exists
    cursor.execute(
        """
        SELECT id
        FROM users
        WHERE username = ? OR email = ?
        """,
        (username, email)
    )

    existing_user = cursor.fetchone()

    if existing_user:
        conn.close()
        return False

    # Hash password
    hashed_password = generate_password_hash(password)

    # Insert new user
    cursor.execute(
        """
        INSERT INTO users (username, email, password)
        VALUES (?, ?, ?)
        """,
        (username, email, hashed_password)
    )

    conn.commit()
    conn.close()

    return True


def login_user(username, password):
    """
    Authenticate a user.
    Returns the user record if successful, otherwise None.
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT *
        FROM users
        WHERE username = ?
        """,
        (username,)
    )

    user = cursor.fetchone()

    conn.close()

    if user and check_password_hash(user["password"], password):
        return user

    return None