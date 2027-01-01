# Login Attack Detector

A Python script that reads an authentication log and detects
possible brute-force attacks and account compromise.

## What it does
- Reads a log file (time, username, result, IP)
- Counts failed logins per IP address
- Flags a possible compromise when a successful login follows
  more than 3 failed attempts from the same IP

## How to run
1. Put `main.py` and `auth.log` in the same folder
2. Run: `python main.py`

## Example output
POSSIBLE COMPROMISE: bmoreno logged in from 203.0.113.7 at 09:11
  Failed attempts before success: 5

## Note
The log data is sample data created for learning. It is not real.

## Skills used
Python, functions, loops, dictionaries, file handling, log analysis
