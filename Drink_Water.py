import time
from plyer import notification
while True:
    print("please drink water")
    notification.notify(title = "Reminder", message = "Drink water now")
    time.sleep(60*60*24) 