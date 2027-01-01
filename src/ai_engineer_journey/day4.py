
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

logging.basicConfig(
    filename="security_alerts.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logging.info("Alert 104 created for IP 192.0.2.40")
logging.error("InvalidAlertError: Empty IP address detected")

        