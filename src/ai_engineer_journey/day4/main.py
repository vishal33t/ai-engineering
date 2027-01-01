from alert_processor import SecurityAlert, process_alert


def main() -> None:

    alerts = [
        SecurityAlert(
            101,
            "192.0.2.10",
            "HIGH",
            "Suspicious login detected"
        ),

        SecurityAlert(
            102,
            "192.0.2.20",
            "LOW",
            "Normal network activity"
        ),

        SecurityAlert(
            103,
            "invalid-ip",
            "HIGH",
            "Invalid IP example"
        ),

        SecurityAlert(
            104,
            "192.0.2.40",
            "UNKNOWN",
            "Invalid severity example"
        )
    ]

    for alert in alerts:

        result = process_alert(alert)

        if result:
            print(f"Alert {alert.alert_id}: SUCCESS")

        else:
            print(f"Alert {alert.alert_id}: FAILED")


if __name__ == "__main__":
    main()