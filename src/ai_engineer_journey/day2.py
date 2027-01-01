# 3. Optional types
# Sometimes a value might be missing.

def get_description(description: str | None) -> str:
    if description is None:
        return "No description available"

    return description
print(get_description(None))
print(get_description("Suspicious login detected"))

# 4. Union types

# A value might support more than one type.\
def display_alert_id(alert_id: int | str) -> str:
    return f"Alert ID: {alert_id}"


print(display_alert_id(101))
print(display_alert_id("ALT-101"))