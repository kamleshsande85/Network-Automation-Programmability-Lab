"""Push a small, documented configuration change to authorized lab routers.

Set NET_USERNAME and NET_PASSWORD in your environment before running.
Review target addresses and intended changes before execution.
"""
import os
from netmiko import ConnectHandler

USERNAME = os.environ.get("NET_USERNAME")
PASSWORD = os.environ.get("NET_PASSWORD")
if not USERNAME or not PASSWORD:
    raise SystemExit("Set NET_USERNAME and NET_PASSWORD before running this lab.")

DEVICES = [
    {"host": "172.16.10.1", "loopback_ip": "1.1.1.1"},
    {"host": "172.16.10.2", "loopback_ip": "2.2.2.2"},
]

for device in DEVICES:
    host = device["host"]
    loop_ip = device["loopback_ip"]
    commands = [
        "interface Loopback0",
        f"ip address {loop_ip} 255.255.255.255",
        "no shutdown",
        "router ospf 1",
        "network 172.16.10.0 0.0.0.255 area 0",
        f"network {loop_ip} 0.0.0.0 area 0",
    ]
    connection = None
    print(f"Applying lab configuration to {host}...")
    try:
        connection = ConnectHandler(
            device_type="cisco_ios",
            host=host,
            username=USERNAME,
            password=PASSWORD,
        )
        connection.send_config_set(commands)
        connection.save_config()
        print(f"Configuration applied and saved on {host}.")
    except Exception as exc:
        print(f"Configuration failed on {host}: {type(exc).__name__}")
    finally:
        if connection is not None:
            connection.disconnect()
