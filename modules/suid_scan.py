import subprocess

# High-risk GTFOBins-based binaries
GTFOBINS = [
    "find", "vim", "nmap", "perl", "python", "bash",
    "less", "more", "awk", "cp", "nano"
]


def scan_suid_binaries():
    print("\n[*] Scanning for SUID binaries...\n")

    try:
        process = subprocess.Popen(
            "find / -perm -4000 -type f 2>/dev/null",
            shell=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL
        )

        output, _ = process.communicate()
        result = output.decode().split("\n")

        # Remove empty entries
        suid_list = [bin for bin in result if bin]

        return suid_list

    except Exception as e:
        print(f"[!] Error scanning SUID binaries: {e}")
        return []


def analyze_suid_binaries(suid_list):
    findings = []

    for binary in suid_list:
        name = binary.split("/")[-1]

        if name in GTFOBINS:
            findings.append({
                "binary": binary,
                "risk": "HIGH",
                "reason": "GTFOBins exploitable"
            })
        else:
            findings.append({
                "binary": binary,
                "risk": "LOW",
                "reason": "Standard SUID binary"
            })

    return findings


def print_suid_findings(findings):
    print("========== SUID SCAN RESULTS ==========\n")

    if not findings:
        print("[!] No SUID binaries found or scan failed.\n")

    for item in findings:
        if item['risk'] == "HIGH":
            print(f"[HIGH] {item['binary']} → {item['reason']}")
        else:
            print(f"[LOW]  {item['binary']} → {item['reason']}")

    print("\n=======================================\n")