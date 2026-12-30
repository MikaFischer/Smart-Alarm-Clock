import datetime as dt
import threading
from alarm_manager import AlarmManager
from alarm_storage import save_alarms, load_alarms

now = dt.datetime.now()
valid_options = list(range(1, 5))
alarm_manager = AlarmManager()
alarm_manager.alarms = load_alarms()
alarm_manager.update_missed_alarms()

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
try:
    while True:
        print("1. Set alarm")
        print("2. View alarms")
        print("3. Remove Alarm")
        print("4. Exit")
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
                    save_alarms(alarm_manager.alarms)

                else:
                    print("Invalid time or format, please try again (HH:MM)")


            elif option == 2:
                alarm_manager.view_alarms()

            elif option == 3:
                if alarm_manager.alarms:
                    for index, alarm in enumerate(alarm_manager.alarms, start=1):
                        print(f"{index}. {alarm.time}")

                    try:
                        selected_option = int(input("Which alarm would you like to remove? "))
                        if 1 <= selected_option <= len(alarm_manager.alarms):
                            selected_alarm = alarm_manager.alarms[selected_option - 1]
                            result = alarm_manager.remove_alarm(selected_alarm)
                            if result:
                                print(f"Successfully deleted alarm {selected_option}")
                                save_alarms(alarm_manager.alarms)
                            else:
                                print("Alarm could not be deleted")
                        else:
                            print("The number you selected is not on the list")
                    except ValueError:
                        print("Please enter a valid number")
                else:
                    print("There are currently no active alarms set")

            elif option == 4:
                break

        else:
            print("Invalid option selected")
except KeyboardInterrupt:
    print("The program has been shutdown")
finally:
    alarm_manager.stop_event.set()
    thread.join()
