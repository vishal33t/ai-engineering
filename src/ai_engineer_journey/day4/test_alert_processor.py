import pytest

from alert_processor import (
    SecurityAlert,
    InvalidAlertError,
    process_alert
)


def test_valid_alert():

    alert = SecurityAlert(
        101,
        "192.0.2.10",
        "HIGH",
        "Test alert"
    )

    assert process_alert(alert) is True


def test_invalid_ip():

    alert = SecurityAlert(
        102,
        "invalid-ip",
        "HIGH",
        "Test alert"
    )

    with pytest.raises(InvalidAlertError):
        alert.validate()


def test_invalid_severity():

    alert = SecurityAlert(
        103,
        "192.0.2.20",
        "UNKNOWN",
        "Test alert"
    )

    with pytest.raises(InvalidAlertError):
        alert.validate()


def test_high_risk_alert():

    alert = SecurityAlert(
        104,
        "192.0.2.30",
        "HIGH",
        "Test alert"
    )

    assert alert.is_high_risk() is True


def test_low_risk_alert():

    alert = SecurityAlert(
        105,
        "192.0.2.40",
        "LOW",
        "Test alert"
    )

    assert alert.is_high_risk() is False