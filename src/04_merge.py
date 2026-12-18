"""
Step 4 - Put my coffee data, health data and exam dates into one table.

Input : data/processed/daily_coffee.csv, data/processed/daily_health.csv,
        data/processed/exam_dates.csv
Output: data/processed/daily_data.csv  (one row per day, I use this table for all my analysis)

I add 4 new columns:
  in_semester : True if there were classes or exams that day
  weekend     : True on Saturday and Sunday
  exam_day    : True if I had a midterm or a final that day
  exam_window : True on an exam day and the 3 days before it
"""
import pandas as pd

coffee = pd.read_csv("data/processed/daily_coffee.csv", parse_dates=["date"]).set_index("date")
health = pd.read_csv("data/processed/daily_health.csv", parse_dates=["date"]).set_index("date")
exams = pd.read_csv("data/processed/exam_dates.csv", parse_dates=["date"])

# 1. Put coffee and health side by side, and keep only the days I have coffee data for
df = pd.concat([coffee, health], axis=1, sort=True)
df = df.loc["2025-11-30":"2026-11-27"]
df["coffee_count"] = df["coffee_count"].astype(int)
df["steps"] = df["steps"].astype(int)
df["night_steps"] = df["night_steps"].astype(int)

# 2. Semester days (I took these dates from the academic calendar)
df["in_semester"] = False
df.loc["2025-11-30":"2026-01-13", "in_semester"] = True   # Fall 2025
df.loc["2026-02-16":"2026-06-10", "in_semester"] = True   # Spring 2026
df.loc["2026-09-28":"2026-11-27", "in_semester"] = True   # Fall 2026

# 3. Weekends
# My first day, 30 Nov 2025, was a Sunday. So I count how many days passed since then
# and look at the remainder when I divide by 7: 0 = Sunday, 6 = Saturday.
days_passed = (df.index - df.index[0]) / pd.Timedelta(days=1)
day_of_week = days_passed.astype(int) % 7
df["weekend"] = (day_of_week == 0) | (day_of_week == 6)

# 4. Exam days and the 3 days before each exam
df["exam_day"] = False
df["exam_window"] = False
for exam_date in exams["date"]:
    df.loc[exam_date, "exam_day"] = True
    for k in range(4):   # the exam day, and 1, 2, 3 days before
        df.loc[exam_date - pd.Timedelta(days=k), "exam_window"] = True

# 5. Save
df = df.rename_axis("date").reset_index()
df.to_csv("data/processed/daily_data.csv", index=False)
print(df.shape)
print("Semester days:", df["in_semester"].sum())
print("Exam window days in the semester:", (df["in_semester"] & df["exam_window"]).sum())
