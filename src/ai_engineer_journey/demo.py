# def demo(a,b):
#     print(f"TWO parameter are {a} , {b}")
#     return a+b
# print(demo(4,5))


# def demo(sev):
#     return sev =="High"
# result = demo("High")
# print(result)

# def create_alert(ip, severity="LOW"):
#     return {
#         "ip": ip,
#         "severity": severity
#     }


# print(create_alert("192.0.2.10"))
# print(create_alert("192.0.2.20", "HIGH"))

#-----------------------------------------------
# Create three functions && Type hints:

# get_alert_count(alerts) returns the number of alerts.
# is_high_risk(severity) returns True for HIGH severity.
# get_unique_ips(alerts) returns unique IP addresses.

# def alert_count(alerts: list) -> int:
#     return len(alerts)

# def is_high_risk(severity: str) -> bool:
#     return severity.strip().upper() == "HIGH"
# alerts = [
#     {"ip": "192.0.2.10", "domain": "suspicious.example", "severity": "HIGH"},
#     {"ip": "192.0.2.20", "domain": "normal.example", "severity": "LOW"},
#     {"ip": "192.0.2.40", "domain": "suspicious.example", "severity": "HIGH"},
#     {"ip": "192.0.2.30", "domain": "unknown.example", "severity": "MEDIUM"},
# ]
# print(alert_count(alerts))
# print(is_high_risk("HIGH"))

# for alert in alerts:
#   if is_high_risk(alert["severity"]):
#     print(f"High risk alert: {alert['ip']}")

#----- Error handling and validation:

# Create a program that:

# Accepts two numbers.
# Divides the first by the second.
# Handles invalid inputs.
# Handles division by zero.
# Prints "Calculation completed" using finally.
# try:
#     a = int(input("Enter first number: "))
#     b = int(input("Enter second number: "))
#     result = a / b
#     print(f"Result: {result}")
# except ValueError:
#     print("this is invalid value please enter integer")
# except ZeroDivisionError:
#     print("please dont divide with zero")
# finally:
#     print("calculation is completed")        


# #Custom error handling:
# class  Err(Exception):
#        pass
# def notvalid(alert:dict) -> str:
#     ip = alert.get("ipa")

#     if ip not in alert:
#         raise Err("ip not found")
# try:
#     notvalid({
#         "name": "fdf",
#         "ipa": ""
#     })
# except Err as e:
#     print(e)




#-----------Logging-------------
import logging

# Configure how logs look and what level to show
# logging.basicConfig(
#     level=logging.INFO,
#     format="%(asctime)s - %(levelname)s - %(message)s"
# )

# logging.debug("This won't show because level is set to INFO")
# logging.info("System started successfully")
# logging.warning("Disk space is running low")
# logging.error("Failed to connect to database")
# logging.critical("System crash imminent!")
        
        #saving in file
import logging

logging.basicConfig(
    filename="security_alerts.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logging.info("Alert 104 created for IP 192.0.2.40")
logging.error("InvalidAlertError: Empty IP address detected")

        