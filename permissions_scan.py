import subprocess

# Directories to ignore (pseudo filesystems)
EXCLUDE_PATHS = ["/proc", "/sys", "/dev"]


def is_excluded(path):
    return any(path.startswith(ex) for ex in EXCLUDE_PATHS)


def scan_world_writable_files():
    print("\n[*] Scanning for world-writable files...\n")

    try:
        process = subprocess.Popen(
            "find / -type f -perm -0002 2>/dev/null",
            shell=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL
        )

        output, _ = process.communicate()
        files = output.decode().split("\n")

        # Filter unwanted paths
        clean_files = [f for f in files if f and not is_excluded(f)]

        return clean_files

    except Exception as e:
        print(f"[!] Error scanning writable files: {e}")
        return []


def check_sensitive_files():
    findings = []

    sensitive_files = ["/etc/passwd", "/etc/shadow"]

    for file in sensitive_files:
        try:
            process = subprocess.Popen(
                f"ls -l {file}",
                shell=True,
                stdout=subprocess.PIPE,
                stderr=subprocess.DEVNULL
            )

            output, _ = process.communicate()
            result = output.decode().strip()

            # Example: -rw-r--r--
            permissions = result.split()[0]

            # Check if "others" or "group" has write permission
            if permissions[5] == "w" or permissions[8] == "w":
                findings.append({
                    "file": file,
                    "risk": "HIGH",
                    "reason": "Writable sensitive file"
                })

        except:
            continue

    return findings


def analyze_permissions(files):
    findings = []

    for f in files:
        findings.append({
            "file": f,
            "risk": "MEDIUM",
            "reason": "World-writable file"
        })

    return findings


def print_permission_findings(findings, sensitive):
    print("========== PERMISSION SCAN RESULTS ==========\n")

    if not findings and not sensitive:
        print("[+] No weak permissions found.\n")

    for item in findings:
        print(f"[MEDIUM] {item['file']} → {item['reason']}")

    for item in sensitive:
        print(f"[HIGH] {item['file']} → {item['reason']}")

    print("\n=============================================\n")