from datetime import datetime
import re
import sqlite3
from flask import Flask, render_template, request

app = Flask(__name__)
DATABASE = "password_history.db"


def get_db_connection():
    """Create a SQLite connection and return rows as dictionaries."""
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


def init_db():
    """Create the history table if it does not already exist."""
    connection = get_db_connection()
    connection.execute("""
        CREATE TABLE IF NOT EXISTS password_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            score INTEGER NOT NULL,
            strength TEXT NOT NULL,
            checked_at TEXT NOT NULL
        )
    """)
    connection.commit()
    connection.close()


def analyze_password(password):
    """
    Analyze password characteristics.

    The actual password is never stored in the database.
    The score is based on length and character variety.
    """
    length = len(password)
    has_upper = bool(re.search(r"[A-Z]", password))
    has_lower = bool(re.search(r"[a-z]", password))
    has_number = bool(re.search(r"\d", password))
    has_special = bool(re.search(r"[^A-Za-z0-9]", password))

    # Start with points for length, capped at 40.
    length_score = min(length * 4, 40)

    # Character variety contributes up to 40 points.
    variety_score = sum([
        10 if has_upper else 0,
        10 if has_lower else 0,
        10 if has_number else 0,
        10 if has_special else 0,
    ])

    # Bonus for longer passwords.
    bonus = 20 if length >= 12 else 10 if length >= 8 else 0

    score = min(length_score + variety_score + bonus, 100)

    # Avoid calling a very short password "strong" even if varied.
    if score < 50 or length < 6:
        strength = "Weak"
    elif score < 80 or length < 10:
        strength = "Medium"
    else:
        strength = "Strong"

    suggestions = []

    if length < 12:
        suggestions.append("Use at least 12 characters.")
    if not has_upper:
        suggestions.append("Add uppercase letters (A-Z).")
    if not has_lower:
        suggestions.append("Add lowercase letters (a-z).")
    if not has_number:
        suggestions.append("Include numbers (0-9).")
    if not has_special:
        suggestions.append("Include special characters such as !, @, #, or $.")
    if length >= 12 and has_upper and has_lower and has_number and has_special:
        suggestions.append("Great job! Keep it unique and avoid reusing it on other sites.")

    return {
        "length": length,
        "has_upper": has_upper,
        "has_lower": has_lower,
        "has_number": has_number,
        "has_special": has_special,
        "score": score,
        "strength": strength,
        "suggestions": suggestions,
    }


@app.route("/", methods=["GET", "POST"])
def index():
    """Display the checker and process password analysis submissions."""
    result = None

    if request.method == "POST":
        password = request.form.get("password", "")
        result = analyze_password(password)

        # Only score, strength, and timestamp are stored.
        # The actual password is deliberately NOT written to SQLite.
        connection = get_db_connection()
        connection.execute(
            """
            INSERT INTO password_history (score, strength, checked_at)
            VALUES (?, ?, ?)
            """,
            (
                result["score"],
                result["strength"],
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            ),
        )
        connection.commit()
        connection.close()

    connection = get_db_connection()
    history = connection.execute(
        """
        SELECT score, strength, checked_at
        FROM password_history
        ORDER BY id DESC
        LIMIT 10
        """
    ).fetchall()
    connection.close()

    return render_template("index.html", result=result, history=history)


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
