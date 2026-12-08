import datetime as dt

now = dt.datetime.now()

print("======================")
print("  SMART ALARM CLOCK")
print("======================")

print(f"Date: {now.strftime('%A, %B %d, %Y')}")
print(f"Current Time: {now.strftime('%H:%M:%S')}")

while True:
    alarm_input = input("Set an alarm (HH:MM): ")

    try:
        alarm = dt.datetime.strptime(alarm_input, '%H:%M').time()
        print(f"Alarm successfully set for {alarm_input}")
        break

    except ValueError:
        print("Invalid time or format, please try again (HH:MM)")
