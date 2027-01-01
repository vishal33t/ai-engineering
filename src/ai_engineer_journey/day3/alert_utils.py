from models import AlertRecord


def get_high_risk_alerts(
    alerts: list[AlertRecord]
) -> list[AlertRecord]:

    return [
        alert
        for alert in alerts
        if alert.is_high_risk()
    ]


def get_open_alerts(
    alerts: list[AlertRecord]
) -> list[AlertRecord]:

    return [
        alert
        for alert in alerts
        if alert.status == "OPEN"
    ]


def get_unique_ips(
    alerts: list[AlertRecord]
) -> set[str]:

    return {
        alert.ip_address
        for alert in alerts
    }


def get_alert_summary(
    alerts: list[AlertRecord]
) -> dict[str, int]:

    return {
        "total": len(alerts),
        "high_risk": len(get_high_risk_alerts(alerts)),
        "open": sum(
            1 for alert in alerts
            if alert.status == "OPEN"
        ),
        "closed": sum(
            1 for alert in alerts
            if alert.status == "CLOSED"
        )
    }


def find_alert_by_id(
    alerts: list[AlertRecord],
    alert_id: int
) -> AlertRecord | None:

    for alert in alerts:
        if alert.alert_id == alert_id:
            return alert
    return None
