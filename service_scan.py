import subprocess
import os


def get_services():
    print("\n[*] Scanning system services...\n")

    services = []

    try:
        output = subprocess.check_output(
            "systemctl list-unit-files --type=service --no-pager --no-legend",
            shell=True,
            stderr=subprocess.DEVNULL
        ).decode()

        lines = output.split("\n")

        for line in lines:
            if ".service" in line:
                service_name = line.split()[0]

                # Skip template services like getty@.service
                if "@" in service_name:
                    continue

                services.append(service_name)

    except:
        pass

    return services


def get_service_exec(service):
    try:
        output = subprocess.check_output(
            f"systemctl show {service} --property=ExecStart --no-pager",
            shell=True,
            stderr=subprocess.DEVNULL
        ).decode()

        exec_line = output.split("=", 1)[1].strip()

        if not exec_line:
            return None

        parts = exec_line.split()

        for part in parts:
            if part.startswith("/"):
                return part

    except:
        return None

    return None


def analyze_services(services):
    findings = []

    for service in services:
        exec_path = get_service_exec(service)

        if exec_path and os.path.exists(exec_path):

            if os.access(exec_path, os.W_OK):
                findings.append({
                    "service": service,
                    "path": exec_path,
                    "risk": "HIGH",
                    "reason": "Writable service binary (possible privilege escalation)"
                })

    return findings


def print_service_findings(findings):
    print("========== SERVICE SCAN RESULTS ==========\n")

    if not findings:
        print("[+] No service misconfigurations found.\n")

    for item in findings:
        print(f"[HIGH] {item['service']} → {item['path']}")
        print(f"Reason: {item['reason']}\n")

    print("==========================================\n")