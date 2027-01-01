from dataclasses import dataclass


@dataclass
class AlertRecord:
    alert_id: int
    ip_address: str
    severity: str
    description: str
    status: str = "OPEN"

    def is_high_risk(self) -> bool:
        return self.severity == "HIGH"

    def close_alert(self) -> None:
        self.status = "CLOSED"

    def update_severity(self, new_severity: str) -> None:
        valid_severities = {"LOW", "MEDIUM", "HIGH"}
        formatted_severity = new_severity.upper()

        if formatted_severity in valid_severities:
            self.severity = formatted_severity
        else:
            print(f"Invalid severity '{new_severity}'. Must be LOW, MEDIUM, or HIGH.")

    def display_info(self) -> None:
        print(f"Alert ID: {self.alert_id}")
        print(f"IP Address: {self.ip_address}")
        print(f"Severity: {self.severity}")
        print(f"Description: {self.description}")
        print(f"Status: {self.status}")
        print("------------------------")
