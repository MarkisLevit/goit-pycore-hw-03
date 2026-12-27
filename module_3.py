import datetime

# current_datetime = datetime.now()
# print(current_datetime.tzinfo)
# current_datetime = datetime.now()
# print(current_datetime.time())
# print(current_datetime.year)
# print(current_datetime.month)
# print(current_datetime.date())
# print(current_datetime.hour)
# print(current_datetime.minute)
# print(current_datetime.second)
# print(current_datetime.microsecond)
# print(current_datetime.tzinfo)
date_part = datetime.date(2025, 12, 23)
time_part = datetime.time(18, 30, 45)
combient_datetime = datetime.datetime.combine(date_part, time_part)
print(combient_datetime)



# now = datetime.now()
# print(now)