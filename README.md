---

#  heartbeat.py

A Python program with two classes, `Date` and `Heartbeat`, that calculates a person's age and maximum heart rate.

### How It Works

The `Date` class validates the month, the year, and the day, using `days_per_month` for the days in each month and a leap year check for February 29. The `Heartbeat` class stores a first name, a last name, and a birth date. Its `calculate()` method subtracts the birth year from the current year, minus 1 if this year's birthday has not passed yet, and `max_heart_rate()` returns `220 - age`.

### Features

- Classes and objects
- Validation with `raise ValueError`
- Leap year check
- Current date with `date.today()`

### How to Run

```bash
python heartbeat.py
```

### Example

For a birth date of May 21, 1970:

```


My age is 56
My max heart rate is 164
```

The age depends on the current date.
