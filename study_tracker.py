import csv
import matplotlib.pyplot as plt
import sys

totals = {}
daily_totals = {}

filename = sys.argv[1] if len(sys.argv) > 1 else r"C:\Users\User\Desktop\Study_Tracker_Project\study_log.csv"
with open(filename, "r") as file:
    reader = csv.reader(file)

    next(reader)
    for row in reader:
        try:
            date = row[0]
            subject = row[1]
            minutes = int(row[2])

            if date in daily_totals:
                daily_totals[date] += minutes
            else:
                daily_totals[date] = minutes

            if subject in totals:
                totals[subject] += minutes
            else:
                totals[subject] = minutes
        except (IndexError, ValueError):
            print("Skipping incorrect row:", row)
def show_subject_totals(totals):
    for subject, total in totals.items():
        print(subject, ":", total, "minutes")

show_subject_totals(totals)

def calculate_average(total, days):
    return total / days
total_minutes = sum(daily_totals.values())
def show_daily_totals(daily_totals):
    print("\nDaily study time:")

    for date, total in daily_totals.items():
        print(date, ":", total, "minutes")

show_daily_totals(daily_totals)

number_of_days = len(daily_totals)
average = calculate_average(total_minutes, number_of_days)
average = total_minutes / number_of_days
best_day = max(daily_totals, key=daily_totals.get)
worst_day = min(daily_totals, key=daily_totals.get)

print("Best study day:", best_day, daily_totals[best_day], "minutes")
print("Worst study day:", worst_day, daily_totals[worst_day], "minutes")

print("\nAverage study time per day:", average, "minutes")

print("\nTesting average function:")

test_result = calculate_average(100, 2)

print("Expected answer: 50")
print("Actual answer:", test_result)

assert test_result == 50

print("Test passed!")

print("\nTesting best and worst day:")

test_days = {
    "Monday": 60,
    "Tuesday": 120,
    "Wednesday": 90
}

assert max(test_days, key=test_days.get) == "Tuesday"
assert min(test_days, key=test_days.get) == "Monday"

print("Best and worst day tests passed!")

print("\nCreating study time chart...")

subjects = list(totals.keys())
minutes = list(totals.values())

plt.bar(subjects, minutes)

plt.xlabel("Subjects")
plt.ylabel("Study time (minutes)")
plt.title("Subject-wise Study Time")

plt.show()



