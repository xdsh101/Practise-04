from datetime import datetime, date, timedelta
now = datetime.now()
no_microseconds = now.replace(microsecond=0)

print(f"Without microseconds : {no_microseconds}")

