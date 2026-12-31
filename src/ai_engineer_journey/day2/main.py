from alert_utils import is_high_risk, get_alert_count

alerts = [
    {"ip": "192.0.2.10", "severity": "HIGH"},
    {"ip": "192.0.2.20", "severity": "LOW"}
]
print(get_alert_count(alerts))
print(is_high_risk("HIGH"))