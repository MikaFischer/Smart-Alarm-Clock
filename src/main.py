import datetime as dt
import time
from alarms import Alarm, view_alarms, set_alarm, check_alarms

now = dt.datetime.now()
alarms_list = []
valid_options = list(range(1, 4))

print("======================")
print("  SMART ALARM CLOCK")
print("======================")

print(f"Date: {now.strftime('%A, %B %d, %Y')}")
print(f"Current Time: {now.strftime('%H:%M:%S')}")
print(" ")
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
            alarm_data = set_alarm(alarm_input)
            if alarm_data is not None:
                alarms_list.append(alarm_data)
                print(f"Alarm successfully set for {alarm_input}")
            else:
                print("Invalid time or format, please try again (HH:MM)")


        elif option == 2:
            view_alarms(alarms_list)

        elif option == 3:
            break

    else:
        print("Invalid option selected")


while True:
    fired_alarms = check_alarms(alarms_list)
    for alarm in fired_alarms:
        print("WAKE UP! YOUR ALARM IS RINGING!")
    time.sleep(1)
