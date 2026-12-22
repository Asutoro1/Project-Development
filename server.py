# Runs on ONE computer: the server that holds AssetTracking.db
# Run Project.py there once first, to create the tables and your login
import hashlib
import hmac
import sqlite3
from pathlib import Path
from flask import Flask, request
from waitress import serve

DB_PATH = Path(__file__).resolve().parent / "AssetTracking.db"
app = Flask(__name__)


def valid_login(db, auth):
    if not auth or not auth.username or not auth.password:
        return False
    user = db.execute("SELECT salt, password_hash FROM Users WHERE email = ?",
                      (auth.username.lower(),)).fetchone()
    if not user:
        return False
    attempt = hashlib.pbkdf2_hmac("sha256", auth.password.encode(), user[0], 600_000)
    return hmac.compare_digest(user[1], attempt)


@app.post("/assets")
def save_asset():
    db = sqlite3.connect(DB_PATH, timeout=10)
    try:
        if not valid_login(db, request.authorization):
            return {"error": "Login failed"}, 401
        data = request.get_json()
        device = data["device"]  # name, model, manufacturer, type, IP
        with db:  # saves everything, or nothing if something fails
            row = db.execute("SELECT asset_id FROM Assets WHERE system_name = ?",
                             (device[0],)).fetchone()
            if row:
                asset_id = row[0]
                db.execute("""UPDATE Assets SET system_name=?, model=?, manufacturer=?,
                              system_type=?, ipaddress=? WHERE asset_id=?""",
                           (*device, asset_id))
            else:
                asset_id = db.execute("""INSERT INTO Assets
                    (system_name, model, manufacturer, system_type, ipaddress)
                    VALUES (?, ?, ?, ?, ?)""", device).lastrowid
            db.execute("DELETE FROM software WHERE asset_id = ?", (asset_id,))
            db.executemany("""INSERT INTO software
                (asset_id, name, version, manufacturer, model) VALUES (?, ?, ?, ?, ?)""",
                [(asset_id, n, v, device[2], device[1]) for n, v in data["software"]])
        return {"asset_id": asset_id}
    finally:
        db.close()


if __name__ == "__main__":
    # Local only: put an HTTPS reverse proxy in front for other computers
    serve(app, host="127.0.0.1", port=8000)
