from datetime import datetime

current_date_time = datetime.now()
weekday = current_date_time.weekday()
print(current_date_time)
print(weekday)
discount = 0.1
sub_total = 100
if weekday == 1 or weekday == 2:
  print(sub_total * discount)
else:
  print(sub_total)