hour = int(input("Hour: "))
minute = int(input("Minute: "))
second = int(input("Second: "))

second = second + 1
if second == 60:
    second = 0
    minute = minute + 1
    if minute == 60:
        minute = 0
        hour = hour + 1
        if hour == 24:
            hour = 0

print(f"{hour:02d}:{minute:02d}:{second:02d}")
