from modules.system_info import get_system_info, print_system_info
from modules.suid_scan import scan_suid_binaries, analyze_suid_binaries, print_suid_findings
from modules.permissions_scan import (
    scan_world_writable_files,
    analyze_permissions,
    check_sensitive_files,
    print_permission_findings
)
from modules.cron_scan import get_cron_jobs, analyze_cron_jobs, print_cron_findings
from modules.kernel_scan import get_kernel_info, analyze_kernel, print_kernel_findings
from modules.service_scan import get_services, analyze_services, print_service_findings
from modules.report import generate_report

def main():
    print("\n[*] Starting Linux Privilege Escalation Toolkit...\n")

    # Step 1
    system_info = get_system_info()
    print_system_info(system_info)

    # Step 2
    suid_list = scan_suid_binaries()
    findings = analyze_suid_binaries(suid_list)
    print_suid_findings(findings)

    # Step 3: Permission Scan
    writable_files = scan_world_writable_files()
    perm_findings = analyze_permissions(writable_files)
    sensitive_findings = check_sensitive_files()
    print_permission_findings(perm_findings, sensitive_findings)

    # Step 4: Cron Scan
    cron_entries = get_cron_jobs()
    cron_findings = analyze_cron_jobs(cron_entries)
    print_cron_findings(cron_findings)

    # Step 5: Kernel Scan
    kernel_version = get_kernel_info()
    kernel_findings = analyze_kernel(kernel_version)
    print_kernel_findings(kernel_findings)

    # Step 6: Service Scan
    services = get_services()
    service_findings = analyze_services(services)
    print_service_findings(service_findings)

    # Generate Report
    generate_report(
        system_info,
        findings,
        perm_findings + sensitive_findings,
        cron_findings,
        kernel_findings,
        service_findings
        )


if __name__ == "__main__":
    main()