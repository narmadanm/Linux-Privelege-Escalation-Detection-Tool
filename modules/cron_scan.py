import subprocess
import os


def get_cron_jobs():
    print("\n[*] Scanning for cron jobs...\n")

    cron_paths = [
        "/etc/crontab",
        "/etc/cron.d",
        "/etc/cron.daily",
        "/etc/cron.hourly",
        "/etc/cron.weekly",
        "/etc/cron.monthly"
    ]

    cron_entries = []

    for path in cron_paths:
        try:
            if os.path.isfile(path):
                output = subprocess.check_output(f"cat {path}", shell=True).decode()
                cron_entries.append((path, output))

            elif os.path.isdir(path):
                files = os.listdir(path)
                for f in files:
                    full_path = os.path.join(path, f)
                    try:
                        content = subprocess.check_output(f"cat {full_path}", shell=True).decode()
                        cron_entries.append((full_path, content))
                    except:
                        cron_entries.append((full_path, "FILE"))

        except:
            continue

    return cron_entries


def check_writable(file_path):
    return os.access(file_path, os.W_OK)


def analyze_cron_jobs(cron_entries):
    findings = []

    for path, content in cron_entries:

        # Case 1: cron file itself writable
        if check_writable(path):
            findings.append({
                "path": path,
                "risk": "HIGH",
                "reason": "Writable cron file"
            })

        # Case 2: parse cron entries
        if content != "FILE":
            lines = content.split("\n")

            for line in lines:
                line = line.strip()

                # Skip comments and empty lines
                if not line or line.startswith("#"):
                    continue

                parts = line.split()

                # Standard cron format: min hr dom mon dow user command
                if len(parts) >= 6:
                    try:
                        # Extract command (after user field)
                        command = " ".join(parts[6:]) if len(parts) > 6 else parts[5]

                        # Extract executable path
                        command_path = command.split()[0]

                        # Check only absolute paths
                        if command_path.startswith("/"):

                            if os.path.exists(command_path) and os.access(command_path, os.W_OK):
                                findings.append({
                                    "path": command_path,
                                    "risk": "HIGH",
                                    "reason": "Writable script executed by cron"
                                })

                    except:
                        continue

    return findings


def print_cron_findings(findings):
    print("========== CRON SCAN RESULTS ==========\n")

    if not findings:
        print("[+] No cron misconfigurations found.\n")

    for item in findings:
        print(f"[HIGH] {item['path']} → {item['reason']}")

    print("\n=======================================\n")