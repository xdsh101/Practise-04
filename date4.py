from datetime import datetime, date, timedelta
date1 = datetime.strptime(input("Enter date 1: "), "%Y-%m-%d %H:%M:%S")
date2 = datetime.strptime(input("Enter date 2: "), "%Y-%m-%d %H:%M:%S")
difference_in_seconds = int((date2 - date1).total_seconds())

print(f"Date 1: {date1}")
print(f"Date 2: {date2}")
print(f"Difference: {difference_in_seconds} seconds")
