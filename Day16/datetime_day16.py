# Python Date and Time Module — Complete Examples (Day 16)
# Prepared for: Estiak Ahamed Tasin

import datetime
from datetime import datetime as dt, date, time, timedelta

# ==========================================
# 1. GETTING DATETIME INFORMATION & TIMESTAMP
# ==========================================
print("1. Attributes in datetime module:", [i for i in dir(datetime) if not i.startswith("__")])

now = dt.now()
print("\nCurrent datetime:", now)
print(f"Day: {now.day}, Month: {now.month}, Year: {now.year}, Hour: {now.hour}, Minute: {now.minute}, Second: {now.second}")
print("Unix Timestamp:", now.timestamp())
print(f"Formatted manually: {now.day}/{now.month}/{now.year}, {now.hour}:{now.minute}")


# ==========================================
# 2. FORMATTING DATE OUTPUT USING strftime()
# ==========================================
new_year_2020 = dt(2020, 1, 1)
print("\n2. Custom datetime (2020-01-01):", new_year_2020)
print("   Time (H:M:S)        :", now.strftime("%H:%M:%S"))
print("   Time one (mm/dd/YY) :", now.strftime("%m/%d/%Y, %H:%M:%S"))
print("   Time two (dd/mm/YY) :", now.strftime("%d/%m/%Y, %H:%M:%S"))


# ==========================================
# 3. STRING TO TIME USING strptime()
# ==========================================
date_string = "5 December, 2019"
date_object = dt.strptime(date_string, "%d %B, %Y")
print("\n3. date_string =", date_string)
print("   date_object =", date_object)


# ==========================================
# 4. USING date AND time OBJECTS
# ==========================================
d = date(2020, 1, 1)
today = date.today()
print("\n4. Custom date :", d)
print("   Today's date:", today, f"(Year: {today.year}, Month: {today.month}, Day: {today.day})")

a = time()
b = time(10, 30, 50)
c = time(hour=10, minute=30, second=50)
d_time = time(10, 30, 50, 200555)
print("   Time objects:", a, "|", b, "|", c, "|", d_time)


# ==========================================
# 5. DIFFERENCE BETWEEN TWO POINTS IN TIME & timedelta
# ==========================================
today_d = date(year=2019, month=12, day=5)
new_year_d = date(year=2020, month=1, day=1)
print("\n5. Time left for new year (date)    :", new_year_d - today_d)

t1 = dt(year=2019, month=12, day=5, hour=0, minute=59, second=0)
t2 = dt(year=2020, month=1, day=1, hour=0, minute=0, second=0)
print("   Time left for new year (datetime):", t2 - t1)

td1 = timedelta(weeks=12, days=10, hours=4, seconds=20)
td2 = timedelta(days=7, hours=5, minutes=3, seconds=30)
print("   timedelta difference (t3)        :", td1 - td2)
