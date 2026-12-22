import datetime as dt
import threading
from alarm_manager import AlarmManager

now = dt.datetime.now()
valid_options = list(range(1, 4))
alarm_manager = AlarmManager(dt.datetime.now)

print("======================")
print("  SMART ALARM CLOCK")
print("======================")

print(f"Date: {now.strftime('%A, %B %d, %Y')}")
print(f"Current Time: {now.strftime('%H:%M:%S')}")
print(" ")
thread = threading.Thread(
    target = alarm_manager.alarm_monitor,
    name = "AlarmMonitor"
)
thread.start()
while True:
    print("1. Set alarm")
    print("2. View alarms")
    print(" 3. Exit")
    print(" ")
    try:
        option = int(input("Choose an option: "))

    except ValueError:
        print("Invalid option selected")
        continue

    if option in valid_options:
        if option == 1:
            alarm_input = input("Set an alarm (HH:MM): ")
            alarm = alarm_manager.set_alarm(alarm_input)
            if alarm is not None:
                print(f"Alarm successfully set for {alarm_input}")
            else:
                print("Invalid time or format, please try again (HH:MM)")


        elif option == 2:
            alarm_manager.view_alarms()

        elif option == 3:
            alarm_manager.stop_event.set()
            thread.join()
            break

    else:
        print("Invalid option selected")
