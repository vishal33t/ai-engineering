from models import AlertRecord

from alert_utils import (
    get_high_risk_alerts,
    get_open_alerts,
    get_unique_ips,
    get_alert_summary,
    find_alert_by_id
)


def main() -> None:

    alerts = [
        AlertRecord(
            101,
            "192.0.2.10",
            "HIGH",
            "Suspicious login detected"
        ),
        AlertRecord(
            102,
            "192.0.2.20",
            "LOW",
            "Normal network activity"
        ),
        AlertRecord(
            103,
            "192.0.2.10",
            "HIGH",
            "Repeated failed login attempts"
        ),
        AlertRecord(
            104,
            "192.0.2.40",
            "MEDIUM",
            "Unusual traffic detected"
        )
    ]

    print("===== ALL SECURITY ALERTS =====")
    for alert in alerts:
        alert.display_info()

    print("\n===== HIGH RISK ALERTS =====")
    for alert in get_high_risk_alerts(alerts):
        alert.display_info()

    print("\n===== UNIQUE IP ADDRESSES =====")
    print(get_unique_ips(alerts))

    print("\n===== CLOSE ALERT 101 =====")
    alerts[0].close_alert()
    alerts[0].display_info()

    print("\n===== OPEN ALERTS =====")
    for alert in get_open_alerts(alerts):
        alert.display_info()

    print("\n===== UPDATE SEVERITY (ALERT 104) =====")
    alerts[3].update_severity("CRITICAL")  # Should be rejected
    alerts[3].update_severity("HIGH")      # Should succeed
    alerts[3].display_info()

    print("\n===== FIND ALERT BY ID =====")
    found = find_alert_by_id(alerts, 104)
    if found:
        print("Found Alert 104:")
        found.display_info()

    missing = find_alert_by_id(alerts, 999)
    print(f"Search for ID 999 returned: {missing}")

    print("\n===== UPDATED ALERT SUMMARY =====")
    print(get_alert_summary(alerts))


if __name__ == "__main__":
    main()
