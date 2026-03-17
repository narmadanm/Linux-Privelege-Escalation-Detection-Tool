from datetime import datetime


def generate_report(system_info, suid, perms, cron, kernel, services):
    filename = "/home/ubuntu/report.txt"

    with open(filename, "w") as f:
        f.write("===== Linux Privilege Escalation Report =====\n")
        f.write(f"Generated on: {datetime.now()}\n\n")

        # System Info
        f.write("---- SYSTEM INFORMATION ----\n")
        for key, value in system_info.items():
            f.write(f"{key}: {value}\n")
        f.write("\n")

        # SUID
        f.write("---- SUID FINDINGS ----\n")
        for item in suid:
            f.write(f"[{item['risk']}] {item['binary']} - {item['reason']}\n")
        f.write("\n")

        # Permissions
        f.write("---- PERMISSION FINDINGS ----\n")
        for item in perms:
            f.write(f"[{item['risk']}] {item['file']} - {item['reason']}\n")
        f.write("\n")

        # Cron
        f.write("---- CRON FINDINGS ----\n")
        for item in cron:
            f.write(f"[{item['risk']}] {item['path']} - {item['reason']}\n")
        f.write("\n")

        # Kernel
        f.write("---- KERNEL FINDINGS ----\n")
        for item in kernel:
            f.write(f"[{item['risk']}] {item['kernel']} - {item['reason']}\n")
        f.write("\n")

        # Services
        f.write("---- SERVICE FINDINGS ----\n")
        for item in services:
            f.write(f"[{item['risk']}] {item['service']} - {item['reason']}\n")
        f.write("\n")

    print(f"\n[+] Report saved to {filename}\n")