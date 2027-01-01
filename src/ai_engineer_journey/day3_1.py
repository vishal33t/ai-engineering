#OOP concepts in Python

class SecurityAlert:
    def __init__(self, alert_id: int, ip: str, severity: str):
        self.alert_id = alert_id
        self.ip = ip
        self.severity = severity

    def is_high_risk(self) -> bool:
        return self.severity == "HIGH"

    def display(self) -> None:
        print(f"Alert ID: {self.alert_id}")
        print(f"IP Address: {self.ip}")
        print(f"Severity: {self.severity}")


alert = SecurityAlert(101, "192.0.2.10", "HIGH")

alert.display()

print("High Risk:", alert.is_high_risk())