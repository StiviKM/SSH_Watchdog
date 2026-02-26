#!/usr/bin/env python3
import time
import re
import subprocess
import smtplib
from email.message import EmailMessage

CHECK_INTERVAL_SECONDS = 10
ALLOWED_IPS = ["[WORK_PC_IP]", "[ANDROID_IP]", "[HOME_PC_IP]"]

EMAIL_ADDRESS = "your.email@gmail.com"
EMAIL_APP_PASSWORD = "[APP_PASSWORD]"
EMAIL_RECEIVER = "your.email@gmail.com"

def send_email(subject, body):
    msg = EmailMessage()
    msg.set_content(body)
    msg["Subject"] = subject
    msg["From"] = EMAIL_ADDRESS
    msg["To"] = EMAIL_RECEIVER
    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.starttls()
        server.login(EMAIL_ADDRESS, EMAIL_APP_PASSWORD)
        server.send_message(msg)

def monitor_ssh():
    seen_ips = set()
    pattern = re.compile(r"Failed password for .* from (\d+\.\d+\.\d+\.\d+)")
    while True:
        result = subprocess.run(
            ["journalctl", "-t", "sshd", "--since", "1 minute ago", "-o", "short-iso"],
            capture_output=True, text=True
        )
        for line in result.stdout.splitlines():
            match = pattern.search(line)
            if match:
                ip = match.group(1)
                if ip not in ALLOWED_IPS and ip not in seen_ips:
                    print(f"🚨 Detected unauthorized SSH attempt from {ip}")
                    send_email(f"⚠️ SSH Alert: {ip}", f"Unauthorized login attempt detected from {ip}")
                    seen_ips.add(ip)
        time.sleep(CHECK_INTERVAL_SECONDS)

if __name__ == "__main__":
    print("🚀 Starting SSH WatchDog... monitoring SSH login attempts")
    monitor_ssh()