#
ALL created by me.
#


# Asset Tracking System

A Python program for tracking employees, hardware, software and purchases, with an email and password login. Data is stored in SQLite.

## Requirements
- Windows
- Python 3
- For the server only: `py -m pip install flask waitress`

## Run the program
```
py Project.py
```
On the first run you'll be asked to create a login.
If that dosent work check my requirements.txt doccument for an admin account

## Central database (local testing)
1. Run `py Project.py` once to create the tables and login.
2. Start the server with `py server.py`.
3. In a second terminal, run `py client.py`.

The server only accepts connections from the same computer. Use HTTPS before opening it to others.

## Vulnerability checker
```
py vulnerability_checker.py
```
It only checks software that has been mapped to an NVD product, so "no matches" does not mean safe.

This product uses the NVD API but is not endorsed or certified by the NVD.

## Privacy
The program collects computer names, IP addresses, hardware details and installed software. Tell users before collecting it. Never upload the database.
