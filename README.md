Linux Privilege Escalation Detection Toolkit

Overview

This project is an automated security auditing toolkit designed to detect potential privilege escalation vulnerabilities in Linux systems. It simulates real-world red-team enumeration techniques while providing actionable insights for blue-team defense.

Features:

System Information Enumeration
SUID/SGID Binary Detection (GTFOBins-based)
Weak File Permission Analysis
Cron Job Misconfiguration Detection
Service Misconfiguration Scanner (systemd)
Kernel Vulnerability Detection
Automated Report Generation
Risk Classification (High / Medium / Low)

Technologies Used:
Python
Linux (Ubuntu Server)
Bash commands (find, systemctl, crontab, uname)
Security concepts aligned with CompTIA CySA+

How It Works:

The toolkit follows a modular scanning workflow:
System Information Collection
Privilege Escalation Vector Scanning
Vulnerability Analysis
Report Generation

Sample Output:

List of SUID binaries
Writable cron scripts
Weak file permissions
Kernel risk analysis
Service misconfigurations

Disclaimer

This tool is developed for educational and defensive security purposes only.
It does not perform exploitation.

Author

Narmada Madaan