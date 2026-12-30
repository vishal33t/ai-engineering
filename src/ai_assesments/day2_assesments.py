#Process the alerts.
#Remove duplicate IP addresses.
#Identify high-severity alerts.
#Extract suspicious domains.
#Generate a summary report.

alerts = [
    {"ip": "192.0.2.10", "domain": "suspicious.example", "severity": "HIGH"},
    {"ip": "192.0.2.20", "domain": "normal.example", "severity": "LOW"},
    {"ip": "192.0.2.10", "domain": "suspicious.example", "severity": "HIGH"},
    {"ip": "192.0.2.30", "domain": "unknown.example", "severity": "MEDIUM"},
]
unique_ips = set()  
high_alerts = []  
suspicious_domains = set()  
severity_counts = {"HIGH": 0, "MEDIUM": 0, "LOW": 0}
for alert in alerts:
    
    unique_ips.add(alert["ip"])

    
    sev = alert["severity"]
    severity_counts[sev] += 1

   
    if sev == "HIGH":
        high_alerts.append(alert)
        suspicious_domains.add(alert["domain"])


print("===== SECURITY IOC REPORT =====")
print("Total Alerts:", len(alerts))
print("Unique IPs:", len(unique_ips))
print("High Severity Alerts:", len(high_alerts))

print("\nUnique IP Addresses:")
for ip in sorted(unique_ips):
    print(ip)

print("\nHigh Severity Domains:")
for domain in sorted(suspicious_domains):
    print(domain)

print("\nSeverity Summary:")
for severity, count in severity_counts.items():
    print(f"{severity}: {count}")
