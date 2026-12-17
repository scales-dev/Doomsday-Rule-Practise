# Day of week quiz
> A quiz which tells you a possible calender day from January 1st 1800 to December 31st 2199 and asks you to calculate the day of the week

This seemed topical, since on the day of writing this readme a movie named after John Conway's famous Doomsday algorithm
[(Avengers Doomsday)](https://www.marvel.com/movies/avengers-doomsday)
was released in the UK.

## How to play
### Learning
There are a lot of different ways to work out the day of the week from any calender day.
The way I personally learnt was from [here](https://davecturner.github.io/2021/12/27/doomsday-rule.html)
which is how the game breaks down the math.

### Installing Python
Install the latest Python version [here](https://www.python.org/downloads/)
I personally used Python 3.14.4

### Running
Open the terminal and run
```bash
python3 "[quiz.py file path]"
```

## How it works
We create a Month class which allows us to store months name, day count and doomsday value together in a single object
```py
class Month:
    def __init__(self, name, days, doomsday):
        self.name = name
        self.days = days
        self.doomsday = doomsday
```
The day count is needed for being able to pick any possible day in any Month.

We then initialise each month in an array so we can pick one at random later
```py
months = [
    Month("January",    31, 4),
    Month("February",   28, 0),
    Month("March",      31, 0),
    Month("April",      30, 3),
    Month("May",        31, 5),
    Month("June",       30, 1),
    Month("July",       31, 3),
    Month("August",     31, 6),
    Month("September",  30, 2),
    Month("October",    31, 4),
    Month("November",   30, 0),
    Month("December",   31, 2)
]
```

Note that for February, it has a special condition allowing it to have 29 days so we add a getter to the Month class
```py
class Month:
    # ...
    def get_days(self, year):
        # February gets an extra day on leap years!
        return self.days if self.name == "February" and is_leap_year(year) else self.days + 1
```
Where "is_leap_year(year)" is defined as so
```py
# A year is a leap year if its divisible by 4 and either divisible by 400 or not divisible by 100
def is_leap_year(year):
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)
```

We can then pick a random month, day and year as following
```py
def get_random_year():
  return random.randint(1800, 2199)
  
def get_random_month():
  total_months = len(months)
  random_month_index = random.randint(0, total_months-1)
  return months[random_month_index]

def get_random_day(month, year):
  total_days = month.get_days(year)
  return random.randint(1, total_days)
```
Requiring the "[random](https://docs.python.org/3/library/random.html)" library, which is imported at the top using
```py
import random
```

Calculating the day of the week from a calender day can then be done as so
```py
def get_weekday(day, month, year):
  correct_answer = day
  correct_answer += month.doomsday
  correct_answer += get_century_value(year)
  correct_answer += get_year_of_century_value(year)

  if is_pre_leap_day(day, month, year):
    correct_answer -= 1

  return correct_answer % 7
```

This requires helper functions for getting the century and year of century values,
as well as checking if a leap day is yet to occur
```py
def get_century_value(year):
  assert year >= 1000 and year <= 9999

  century = int(str(year)[:2])
  century_leap_index = century % 4
  
  match century_leap_index:
    case 0:
      return 2 # Matches years in 20**
    case 1:
      return 0 # Matches years in 21**
    case 2: 
      return 5 # Matches years in 18**
    case 3:
      return 3 # Matches years in 19**

# Where year of century (0-99) is n:
#   (floor(n/4) * 5) + (n % 4)
def get_year_of_century_value(year):
  assert year >= 1000 and year <= 9999

  year_of_century = int(str(year)[2:])
  leap_year_index = year_of_century // 4
  time_since_leap_year = year_of_century % 4

  return ((leap_year_index * 5) + time_since_leap_year) % 7

# Days before February 29th on leap years need their answer decremented
def is_pre_leap_day(day, month, year):
    # Non leap years don't need decrementing, we ignore them.
    if not is_leap_year(year):
        return False
    return month.name == "January" or (month.name == "February" and day < 29)
```

With these functions, the program can now pick a random calender day, calculate what day of the week it is, and ask the player to guess.
