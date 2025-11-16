import time
from plyer import notification
time.sleep(3600)
notification.notify(
    title="Reminder",
    message="Time to Drink Water",
    timeout=5
    )
print("Notification send succesfully")