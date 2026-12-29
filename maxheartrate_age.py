
from datetime import date

class Date:
    days_per_month = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

    def __init__(self, month, day, year):
        if 0 < month <= 12:
            self.month = month
        else:
            raise ValueError("Invalid value for month: %d" % month)
        if year >= 0:
            self.year = year
        else:
            raise ValueError("Invalid value for year: %d" % year)
        self.day = self.check_day(day)

    def check_day(self, test_day):
        if 0 < test_day <= Date.days_per_month[self.month]:
            return test_day
        elif self.month == 2 and test_day == 29 and (
            self.year % 400 == 0
            or (self.year % 100 != 0 and self.year % 4 == 0)
        ):
            return test_day
        else:
            raise ValueError(
                "Invalid day: %d for month: %d" % (test_day, self.month)
            )

print("----------------------------------------------")

class Heartbeat:
    def __init__(self, first, last, birth_date):
        self.first = first
        self.last = last
        self.birth_date = birth_date

    def calculate(self):
        today = date.today()
        p = self.birth_date
        age = today.year - p.year - ((today.month, today.day) < (p.month, p.day))
        return age

    def max_heart_rate(self):
        rate = 220 - self.calculate()
        return rate

print("----------------------------------------------")

p = Date(5, 21, 1970)
k = Heartbeat("Kat", "Stephens", p)
print("My age is", k.calculate())
print("My max heart rate is", k.max_heart_rate())

