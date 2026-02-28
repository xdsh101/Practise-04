from datetime import datetime, date, timedelta
today = date.today()
five_days_ago = today - timedelta(days=5)

print(f"5 days ago  : {five_days_ago}")
