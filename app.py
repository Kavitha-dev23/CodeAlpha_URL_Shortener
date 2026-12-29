from flask import Flask, render_template, request, jsonify, redirect, url_for
import sqlite3
import secrets
import string
from urllib.parse import urlparse

app = Flask(__name__)
DATABASE = "urls.db"
CODE_LENGTH = 6
ALPHABET = string.ascii_letters + string.digits


def get_db_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


def init_db():
    with get_db_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS urls (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                short_code TEXT NOT NULL UNIQUE,
                original_url TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        connection.commit()


def is_valid_url(value):
    if not isinstance(value, str):
        return False
    value = value.strip()
    try:
        parsed = urlparse(value)
        return parsed.scheme in ("http", "https") and bool(parsed.netloc)
    except ValueError:
        return False


def create_short_code():
    return ''.join(secrets.choice(ALPHABET) for _ in range(CODE_LENGTH))


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/shorten", methods=["POST"])
def shorten_url():
    data = request.get_json(silent=True) or {}
    original_url = data.get("url", "").strip()

    if not is_valid_url(original_url):
        return jsonify({
            "success": False,
            "message": "Please enter a valid URL starting with http:// or https://."
        }), 400

    # Reuse an existing short link if the same URL was already submitted.
    with get_db_connection() as connection:
        existing = connection.execute(
            "SELECT short_code FROM urls WHERE original_url = ?",
            (original_url,)
        ).fetchone()

        if existing:
            short_code = existing["short_code"]
        else:
            short_code = create_short_code()
            while connection.execute(
                "SELECT id FROM urls WHERE short_code = ?", (short_code,)
            ).fetchone():
                short_code = create_short_code()

            connection.execute(
                "INSERT INTO urls (short_code, original_url) VALUES (?, ?)",
                (short_code, original_url)
            )
            connection.commit()

    short_url = request.host_url.rstrip("/") + url_for("redirect_to_original", short_code=short_code)
    return jsonify({
        "success": True,
        "short_code": short_code,
        "short_url": short_url,
        "original_url": original_url
    })


@app.route("/<short_code>")
def redirect_to_original(short_code):
    with get_db_connection() as connection:
        saved_url = connection.execute(
            "SELECT original_url FROM urls WHERE short_code = ?",
            (short_code,)
        ).fetchone()

    if saved_url is None:
        return render_template("not_found.html"), 404

    return redirect(saved_url["original_url"], code=302)


@app.route("/api/health")
def health():
    return jsonify({"status": "ok", "message": "URL Shortener API is running."})


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
