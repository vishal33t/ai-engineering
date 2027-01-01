import logging
import ipaddress
from dataclasses import dataclass


logging.basicConfig(
    filename="security.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


class InvalidAlertError(Exception):
    pass


@dataclass
class SecurityAlert:
    alert_id: int
    ip_address: str
    severity: str
    description: str

    def validate(self) -> None:

        allowed_severities = {"LOW", "MEDIUM", "HIGH"}

        if self.severity not in allowed_severities:
            raise InvalidAlertError(
                f"Invalid severity: {self.severity}"
            )

        try:
            ipaddress.ip_address(self.ip_address)

        except ValueError as error:
            raise InvalidAlertError(
                "Invalid IP address"
            ) from error

    def is_high_risk(self) -> bool:
        return self.severity == "HIGH"


def process_alert(alert: SecurityAlert) -> bool:

    try:
        alert.validate()

    except InvalidAlertError as error:
        logger.error(
            "Alert %s rejected: %s",
            alert.alert_id,
            error
        )
        return False

    logger.info(
        "Alert %s processed successfully",
        alert.alert_id
    )

    if alert.is_high_risk():
        logger.warning(
            "High severity alert detected: %s",
            alert.alert_id
        )

    return True