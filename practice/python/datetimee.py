import datetime

# (YYYY, MM, DD)
date = datetime.date(2018, 5, 8)
today= datetime.date.today()

# (HH, MM, SS)
time = datetime.time(23, 45, 12)
now = datetime.datetime.now()

now = now.strftime("%H:%M:%S %d-%m-%y")
print(date)
print(today)

print(time)
print(now)

target_datetime = datetime.datetime(2026, 8, 27, 3, 0, 0)
current_datetime = datetime.datetime.now()

if target_datetime > current_datetime:
    print("Future")
else:
    print("Past")
