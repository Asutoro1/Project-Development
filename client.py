# Runs on EACH Windows PC: scans it and sends the results to the server
import base64
import getpass
import json
import urllib.request

from Project import get_device_information, _windows_software

SERVER = "http://127.0.0.1:8000"  # change to your https:// address

if not SERVER.startswith(("https://", "http://127.0.0.1")):
    raise SystemExit("Use https so passwords are not sent in plain text.")

email = input("Email: ").strip()
password = getpass.getpass("Password: ")
body = json.dumps({"device": get_device_information(),
                   "software": sorted(set(_windows_software()))}).encode()
token = base64.b64encode(f"{email}:{password}".encode()).decode()
req = urllib.request.Request(SERVER + "/assets", data=body, headers={
    "Content-Type": "application/json", "Authorization": "Basic " + token})

try:
    with urllib.request.urlopen(req, timeout=30) as reply:
        print("Saved as asset", json.load(reply)["asset_id"])
except OSError as error:
    print("Could not send:", error)
