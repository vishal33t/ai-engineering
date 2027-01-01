# Create a class named ThreatIndicator.

# Attributes:

# indicator_id
# ip_address
# severity
# description

# Methods:

# display_info()
# is_high_risk()
# update_severity(new_severity)

# Create two objects and test their methods.

class ThreatIndicator:
    def __init__(self,indicator_id:str, ip_address:str, severity:str,description:str):
        self.indi = indicator_id
        self.ip = ip_address
        self.sev = severity
        self.desc = description

    def display_info(self) -> None:
        print(f"Indicator:{self.indi} | IP : {self.ip}") 
        print(f"Severity : {self.sev} | Description : {self.desc}" ) 

    def high_risk(self) -> bool:
        return self.sev == "High" 
    def update_severity(self, new_severity: str) -> None:
        self.severity = new_severity.strip().upper()
        print(f"[{self.indi}] Severity updated to {self.severity}.")

threat_1 = ThreatIndicator("IND-001","192.0.2.10","HIGH","Known command-and-control server",
)

threat_2 = ThreatIndicator(
    "IND-002","192.0.2.30","MEDIUM","Suspicious port scanning activity",
)    

threat_1.display_info()
print(f"Is {threat_1.indi} high risk? {threat_1.high_risk()}\n")

threat_2.display_info()
print(f"Is {threat_2.indi} high risk? {threat_2.high_risk()}")


threat_2.update_severity("high")
print(
    f"Is {threat_2.indi} high risk now? {threat_2.high_risk()}\n"
)
threat_2.display_info()   




# @DATACLASS
# from dataclasses import dataclass

# @dataclass
# class ThreatIndicator:
#     indicator_id: str
#     ip_address: str
#     severity: str
#     description: str

#     # You still write your custom methods normally!
#     def is_high_risk(self) -> bool:
#         return self.severity.strip().upper() == "HIGH"

#     def update_severity(self, new_severity: str) -> None:
#         self.severity = new_severity.strip().upper()

# # Creating objects works the exact same way
# threat_1 = ThreatIndicator("IND-001", "192.0.2.10", "HIGH", "C2 server")
# threat_2 = ThreatIndicator("IND-001", "192.0.2.10", "HIGH", "C2 server")

        