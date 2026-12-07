import datetime as dt

now = dt.datetime.now()
print("======================")
print("  SMART ALARM CLOCK")
print("======================")

print(f"Date: {now.strftime('%A, %B %d, %Y')}")
print(f"Time: {now.strftime('%H:%M:%S')}")
