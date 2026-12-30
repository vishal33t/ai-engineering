alerts ={
    "alert_id": "ALERT_001",
    "alert_type": "Security",
    "alert_message": "Unauthorized access attempt detected.",
    "risk_level":"High",
    "status": "active"
}
print("Security Alert Report")
print("---------------------")
print(f"ALERT Type |{alerts['alert_type']}")
print(f"ALERT Message |{alerts['alert_message']}")
print(f"Risk Level |{alerts['risk_level']}")
print(f"Status |{alerts['status']}")

alerts["description"] = "This alert indicates that there has been an attempt to access the system without proper authorization. Immediate action is required to investigate and mitigate any potential security threats."

if alerts["risk_level"] == "High":
   print("Require Attendtions")
print(alerts)