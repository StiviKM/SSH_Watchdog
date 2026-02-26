# SSH WatchDog

A lightweight Python-based SSH monitoring tool that watches for unauthorized SSH login attempts and sends email alerts in real-time.

## Features

- 🔍 **Real-time monitoring** of SSH authentication logs via journalctl
- 📧 **Email notifications** for unauthorized login attempts
- 🛡️ **IP whitelisting** to ignore known devices
- 🚫 **Duplicate prevention** - alerts only once per IP address
- ⚡ **Lightweight** - minimal resource usage

## How It Works

SSH WatchDog continuously monitors SSH authentication logs and:
1. Scans `journalctl` for failed SSH login attempts
2. Extracts the source IP address of each failed attempt
3. Checks if the IP is in the whitelist
4. Sends an email alert for unauthorized IPs (only once per IP)
5. Repeats every 10 seconds

## Requirements

- Python 3.6+
- Linux system with systemd (uses `journalctl`)
- SSH server (sshd) running
- Gmail account for sending alerts (or any SMTP server)

## Installation

1. Clone or download the script:
   ```bash
   wget https://raw.githubusercontent.com/StiviKM/SSH_Watchdog/main/SSH_Watchdog.py
   chmod +x SSH_Watchdog.py
   ```

2. Install Python 3 (if not already installed):
   ```bash
   # Fedora/RHEL
   sudo dnf install python3
   
   # Debian/Ubuntu
   sudo apt install python3
   ```

## Configuration

Edit the script and update the following variables:

### 1. Whitelist Your IPs
Add your trusted device IPs to avoid false alerts:
```python
ALLOWED_IPS = ["192.168.1.100", "10.0.0.50", "203.0.113.5"]
```

### 2. Configure Email Settings
Set up your Gmail credentials:
```python
EMAIL_ADDRESS = "your.email@gmail.com"
EMAIL_APP_PASSWORD = "your_app_password_here"
EMAIL_RECEIVER = "your.email@gmail.com"
```

> **Note:** For Gmail, you need to use an [App Password](https://support.google.com/accounts/answer/185833), not your regular password.

### 3. Adjust Check Interval (Optional)
```python
CHECK_INTERVAL_SECONDS = 10  # Check every 10 seconds
```

## Usage

### Run Manually
```bash
sudo python3 SSH_Watchdog.py
```

### Run as a Systemd Service (Recommended)

1. Create a service file:
   ```bash
   sudo nano /etc/systemd/system/ssh-watchdog.service
   ```

2. Add the following content:
   ```ini
   [Unit]
   Description=SSH WatchDog - Monitor SSH login attempts
   After=network.target sshd.service

   [Service]
   Type=simple
   ExecStart=/usr/bin/python3 /path/to/SSH_Watchdog.py
   Restart=always
   User=root

   [Install]
   WantedBy=multi-user.target
   ```

3. Enable and start the service:
   ```bash
   sudo systemctl daemon-reload
   sudo systemctl enable ssh-watchdog
   sudo systemctl start ssh-watchdog
   ```

4. Check status:
   ```bash
   sudo systemctl status ssh-watchdog
   ```

## Email Alert Example

When an unauthorized login attempt is detected, you'll receive an email like:

```
Subject: ⚠️ SSH Alert: 203.0.113.42

Body: Unauthorized login attempt detected from 203.0.113.42
```

## Security Considerations

- **Protect your credentials**: Never commit your actual email password to version control
- **Use App Passwords**: For Gmail, always use App Passwords instead of your main password
- **Limit access**: Run the script as root (required for journalctl access)
- **Firewall**: Consider using fail2ban alongside this tool for automatic IP blocking

## Troubleshooting

### No emails received
- Verify your email credentials are correct
- Check that "Less secure app access" or App Passwords are enabled for Gmail
- Review logs: `sudo journalctl -u ssh-watchdog -f`

### Permission denied errors
- Must run as root to access journalctl SSH logs
- Ensure the script is executable: `chmod +x SSH_Watchdog.py`

### False negatives
- Verify sshd is logging properly: `sudo journalctl -t sshd`
- Check the regex pattern matches your log format

## Contributing

Contributions are welcome! Feel free to open issues or submit pull requests.
