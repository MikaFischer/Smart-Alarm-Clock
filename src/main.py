import datetime as dt
import time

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
            alarm_data = {}

            try:
                alarm = dt.datetime.strptime(alarm_input, '%H:%M').time()
                alarm_data["time"] = alarm
                alarm_data["last_fired"] = None
                alarms_list.append(alarm_data)
                print(f"Alarm successfully set for {alarm_input}")

            except ValueError:
                print("Invalid time or format, please try again (HH:MM)")

        elif option == 2:
            if len(alarms_list) > 0:
                for alarm in alarms_list:
                    print(alarm)
            else:
                print("There are currently no active alarms set")

        elif option == 3:
            break

    else:
        print("Invalid option selected")


while True:
    current_time = dt.datetime.now().time()
    current_date = dt.date.today()
    for alarm in alarms_list:
        if current_time >= alarm["time"] and current_date != alarm["last_fired"]:
            print("WAKE UP! YOUR ALARM IS RINGING!")
            alarm["last_fired"] = current_date
    time.sleep(1)
