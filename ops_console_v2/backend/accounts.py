import bcrypt


class UserObj:
    def __init__(self, username: str, role: str = "user"):
        self.username = username
        self.role = role


def register_user(conn, username: str, password: str, role: str = "user"):
    username = username.strip()
    if not username or not password:
        return False, "Username and password are required."
    pw_hash = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")
    try:
        conn.execute(
            "INSERT INTO users (username, password_hash, role) VALUES (?, ?, ?)",
            (username, pw_hash, role),
        )
        conn.commit()
        return True, "Account created."
    except Exception:
        return False, "Username already exists."


def verify_login(conn, username: str, password: str):
    row = conn.execute(
        "SELECT username, password_hash, role FROM users WHERE username = ?",
        (username.strip(),),
    ).fetchone()
    if not row:
        return None
    db_user, db_hash, db_role = row
    if bcrypt.checkpw(password.encode("utf-8"), db_hash.encode("utf-8")):
        return UserObj(db_user, db_role)
    return None
