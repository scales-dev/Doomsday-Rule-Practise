# There are a lot of different ways to work out the day of the week from any calender day
# The way I personally learnt is from here: https://davecturner.github.io/2021/12/27/doomsday-rule.html

# Needed to pick random day/month/year
import random

# The months each have different days in them and doomsday values
class Month:
    def __init__(self, name, days, doomsday):
        self.name = name
        self.days = days
        self.doomsday = doomsday

    def get_days(self, year):
        # February gets an extra day on leap years!
        return self.days if self.name == "February" and is_leap_year(year) else self.days + 1
        
weekdays = [
  "Sunday",
  "Monday",
  "Tuesday",
  "Wednesday",
  "Thursday",
  "Friday",
  "Saturday"
]

# 30 days has September, April, June and November!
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

# A year is a leap year if its divisible by 4 and either divisible by 400 or not divisible by 100
def is_leap_year(year):
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)

# days before February 29th on leap years need their answer decremented
def is_pre_leap_day(day, month, year):
    # Non leap years don't need decrementing, we ignore them.
    if not is_leap_year(year):
        return False
    return month.name == "January" or (month.name == "February" and day < 29)

def get_random_year():
  # It isn't any extra effort calculating the 1500's or 2500's, but these are the ones I personally commited to memory
  return random.randint(1800, 2199)
  
def get_random_month():
  total_months = len(months)
  random_month_index = random.randint(0, total_months-1)
  return months[random_month_index]

def get_random_day(month, year):
  total_days = month.get_days(year)
  return random.randint(1, total_days)

def add_doomsday_value(start, addition):
  return (start + addition) % 7

# Explained by the "print_doomsday_steps" function
def get_weekday(day, month, year):
  correct_answer = day
  correct_answer += month.doomsday
  correct_answer += get_century_value(year)
  correct_answer += get_year_of_century_value(year)

  if is_pre_leap_day(day, month, year):
    correct_answer -= 1

  return correct_answer % 7

def print_doomsday_steps(day, month, year):
  print("Here are the steps to calculate the right day")
  print("Remembering to do MOD 7 at every step or at the end.")

  correct_answer = day % 7
  print(f"The day of the month ({day}) MOD 7 is {correct_answer}")
  
  correct_answer = add_doomsday_value(correct_answer, month.doomsday)
  print(f"Add the month doomsday, {month.doomsday}, to make the total: {correct_answer}")
  
  century_value = get_century_value(year)
  correct_answer = add_doomsday_value(correct_answer, century_value)
  print(f"Add the century value, {century_value} to make the total: {correct_answer}")
  
  year_of_century_value = get_year_of_century_value(year)
  correct_answer = add_doomsday_value(correct_answer, year_of_century_value)
  print(f"Add the year of century value, {year_of_century_value} to make the total {correct_answer}")
  
  if is_pre_leap_day(day, month, year):
    correct_answer -= 1
    print(f"{year} is a leap year, and the date is before February 29th, so subtract one")

  print(f"Making the final answer {correct_answer}, a {weekdays[correct_answer]}!")

# Easier to read Febraury 1st than Febraury 1
# Alternatively I could've made it display as 1/2, but thats region dependent
def get_day_name(day):
  day_str = str(day);
  # The assignment allowed google for learning, I learnt this BEFORE writing this, I think its cool python and js have this
  # https://stackoverflow.com/questions/69399503/how-to-return-the-last-character-of-a-string-in-python
  match int(day_str[-1]):
    case 1:
      return day_str + "st"
    case 2:
      return day_str + "nd"
    case 3:
      return day_str + "rd"
    case _:
      return day_str + "th"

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

print("Welcome to Jack Scales' quiz!")
print("Days of the week are represented as their index, 1 being Monday, 2 being Tuesday, etc.")

while True:
  random_year = get_random_year()
  random_month = get_random_month()
  random_day = get_random_day(random_month, random_year)

  random_date = f"{random_month.name} {get_day_name(random_day)}, {random_year}"
  print(f"What day of the week is {random_date}:", end=' ')
  while True:
    try:
        # Does % 7 for you, allowing 0 and 7 to be input for Sunday
        user_answer = int(input()) % 7
        break
    except ValueError:
        print("Non number input, please input a number, 1 being Monday, 2 being Tuesday, etc.")
    
  user_input_weekday = weekdays[user_answer]
  correct_answer = get_weekday(random_day, random_month, random_year)
  if (user_answer == correct_answer):
    print(f"Congrats {random_date} is a {user_input_weekday}")
  else:
    print(f"Sorry, {user_input_weekday} is not the right answer.")
    print_doomsday_steps(random_day, random_month, random_year)
    break

print("Thanks for playing, come back soon!")
