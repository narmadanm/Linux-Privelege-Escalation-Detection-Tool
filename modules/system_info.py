import os
import platform
import subprocess


def get_system_info():
    info = {}

    # Current user
    info['user'] = os.getenv("USER")

    # Root check
    info['is_root'] = os.geteuid() == 0

    # UID
    info['uid'] = os.getuid()

    # Groups
    try:
        groups = subprocess.check_output("groups", shell=True).decode().strip()
        info['groups'] = groups
    except:
        info['groups'] = "Unable to fetch"

    # OS details
    info['os'] = platform.system()
    info['os_release'] = platform.release()

    # Kernel info
    try:
        kernel = subprocess.check_output("uname -a", shell=True).decode().strip()
        info['kernel'] = kernel
    except:
        info['kernel'] = "Unable to fetch"

    # PATH
    info['path'] = os.getenv("PATH")

    return info


def print_system_info(info):
    print("\n========== SYSTEM INFORMATION ==========")
    print(f"User: {info['user']}")
    print(f"UID: {info['uid']}")
    print(f"Is Root: {info['is_root']}")
    print(f"Groups: {info['groups']}")
    print(f"OS: {info['os']} {info['os_release']}")
    print(f"Kernel: {info['kernel']}")
    print(f"PATH: {info['path']}")
    print("========================================\n")

    if info['is_root']:
        print("[!] Running as ROOT — No privilege escalation needed.\n")
    else:
        print("[+] Non-root user detected — Scanning required.\n")