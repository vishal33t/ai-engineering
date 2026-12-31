# def demo(a,b):
#     print(f"TWO parameter are {a} , {b}")
#     return a+b
# print(demo(4,5))


# def demo(sev):
#     return sev =="High"
# result = demo("High")
# print(result)

# def create_alert(ip, severity="LOW"):
#     return {
#         "ip": ip,
#         "severity": severity
#     }


# print(create_alert("192.0.2.10"))
# print(create_alert("192.0.2.20", "HIGH"))

#-----------------------------------------------
# Create three functions && Type hints:

# get_alert_count(alerts) returns the number of alerts.
# is_high_risk(severity) returns True for HIGH severity.
# get_unique_ips(alerts) returns unique IP addresses.

def alert_count(alerts: list) -> int:
    return len(alerts)

def is_high_risk(severity: str) -> bool:
    return severity.strip().upper() == "HIGH"
alerts = [
    {"ip": "192.0.2.10", "domain": "suspicious.example", "severity": "HIGH"},
    {"ip": "192.0.2.20", "domain": "normal.example", "severity": "LOW"},
    {"ip": "192.0.2.40", "domain": "suspicious.example", "severity": "HIGH"},
    {"ip": "192.0.2.30", "domain": "unknown.example", "severity": "MEDIUM"},
]
print(alert_count(alerts))
print(is_high_risk("HIGH"))

for alert in alerts:
  if is_high_risk(alert["severity"]):
    print(f"High risk alert: {alert['ip']}")
