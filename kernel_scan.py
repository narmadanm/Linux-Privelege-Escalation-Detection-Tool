import subprocess


# Simulated vulnerable kernel patterns (for demo + learning)
VULNERABLE_KERNELS = [
    "4.",   # very old kernels
    "5.4",  # known vulnerable LTS
    "5.8",
    "4.15"
]


def get_kernel_info():
    try:
        kernel = subprocess.check_output(
            "uname -r",
            shell=True
        ).decode().strip()

        return kernel

    except:
        return "Unknown"


def analyze_kernel(kernel_version):
    findings = []

    vulnerable = False

    for pattern in VULNERABLE_KERNELS:
        if kernel_version.startswith(pattern):
            vulnerable = True
            break

    if vulnerable:
        findings.append({
            "kernel": kernel_version,
            "risk": "HIGH",
            "reason": "Kernel version may be vulnerable to known exploits",
            "mitigation": "Update kernel to latest stable version"
        })
    else:
        findings.append({
            "kernel": kernel_version,
            "risk": "LOW",
            "reason": "Kernel appears up-to-date",
            "mitigation": "Maintain regular updates"
        })

    return findings


def print_kernel_findings(findings):
    print("========== KERNEL SCAN RESULTS ==========\n")

    for item in findings:
        print(f"[{item['risk']}] Kernel: {item['kernel']}")
        print(f"Reason: {item['reason']}")
        print(f"Mitigation: {item['mitigation']}\n")

    print("=========================================\n")