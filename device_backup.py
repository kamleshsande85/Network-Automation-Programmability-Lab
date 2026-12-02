"""Back up running configurations from Cisco IOS lab devices.

Set NET_USERNAME and NET_PASSWORD in your environment before running.
Use this script only on devices you own or are authorized to administer.
"""
import datetime
import os
from pathlib import Path

from netmiko import ConnectHandler

USERNAME = os.environ.get("NET_USERNAME")
PASSWORD = os.environ.get("NET_PASSWORD")
if not USERNAME or not PASSWORD:
    raise SystemExit("Set NET_USERNAME and NET_PASSWORD before running this lab.")

DEVICES = [
    {"name": "R1", "host": "172.16.10.1"},
    {"name": "R2", "host": "172.16.10.2"},
]
BACKUP_DIR = Path("backups")
BACKUP_DIR.mkdir(exist_ok=True)
today = datetime.date.today().isoformat()

for device in DEVICES:
    print(f"Connecting to {device['name']} ({device['host']})...")
    connection = None
    try:
        connection = ConnectHandler(
            device_type="cisco_ios",
            host=device["host"],
            username=USERNAME,
            password=PASSWORD,
        )
        output = connection.send_command("show running-config")
        target = BACKUP_DIR / f"{device['name']}_backup_{today}.txt"
        target.write_text(output, encoding="utf-8")
        try:
            target.chmod(0o600)
        except OSError:
            pass
        print(f"Configuration saved to {target} (contains sensitive device data).")
    except Exception as exc:
        print(f"Backup failed for {device['name']}: {type(exc).__name__}")
    finally:
        if connection is not None:
            connection.disconnect()
