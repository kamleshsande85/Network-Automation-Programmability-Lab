# Lab Security Notes

This repository contains **training examples**, not production-ready device management software.

## Credential handling

The Python scripts `device_backup.py` and `config_push.py` read `NET_USERNAME` and `NET_PASSWORD` from environment variables; do not commit actual passwords, SSH keys, or API tokens.

```bash
export NET_USERNAME='your-lab-username'
read -rsp 'Lab password: ' NET_PASSWORD; echo
export NET_PASSWORD
python device_backup.py
```

Use a different credential from any real enterprise system. If a credential previously committed to this repository was reused outside the isolated lab, **rotate it**. Updating scripts does not erase previous Git history.

## Generated files

Configuration backups may contain SNMP community strings, password hashes, interface descriptions, IP addressing and other sensitive details. The scripts write backups into `backups/`, ignored by Git. Do not publish unsanitized backups.

## Safe operating scope

- Use only network devices you own or are permitted to configure.
- Review `DEVICES` and command lists before running a configuration push.
- Test automation in GNS3 or another isolated environment before deployment.
- Store real credentials in an approved secret manager for production workflows.
- Prefer SSH and modern device APIs over cleartext management protocols.

## Dependencies

Install relevant libraries in a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

This repository's scripts have not been executed or hardware-tested as part of the GitHub documentation audit.
