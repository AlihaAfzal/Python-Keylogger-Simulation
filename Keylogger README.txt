Python Keylogger Simulation
This project is a controlled simulation of a keystroke logger designed to analyze endpoint vulnerabilities and understand the technical risks associated with unauthorized input monitoring.
Features
Background Listener: Monitors keyboard events silently in the background.
Comprehensive Logging: Captures all alphanumeric characters and special keys (Space, Enter, Shift, etc.).
Timestamped Data: All captured keystrokes are recorded with precise timing in a local text file.
Technical Specifications
Language: Python 3.x
Library: Pynput
Storage: Local text file (keylog.txt)
Usage
Install the required library:
pip install pynput


Execute the script:
python3 keylogger.py


Press 'Esc' to stop the listener and save the log.
Defensive Countermeasures
This project explores various methods to defend against keylogging attacks, including:
Endpoint Detection and Response (EDR): Flagging unauthorized API hooks.
Multi-Factor Authentication (MFA): Reducing the impact of stolen credentials.
Keystroke Encryption: Securing data at the hardware/driver level.
Disclaimer: Use of this software for monitoring devices without explicit permission is illegal and unethical.
