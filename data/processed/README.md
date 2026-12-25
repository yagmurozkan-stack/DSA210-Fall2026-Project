# Processed data

These are the only data files in the repo. They are daily summaries, my raw data stays on my computer.

| File | What it is |
|---|---|
| `exam_dates.csv` | My 26 midterms and finals (date, course, exam) from SUCourse announcements |
| `daily_coffee.csv` | Number of coffee purchases per day, from my credit card statements |
| `daily_health.csv` | My daily signals from Apple Health (since 2018) |
| `daily_data.csv` | Everything merged, one row per day (30 Nov 2025 - 27 Nov 2026). The notebooks use this file. |

## Columns in daily_data.csv

| Column | Meaning |
|---|---|
| `date` | The day. A day starts at 04:00, so a late night still counts for the day before. |
| `coffee_count` | Coffee purchases on my card that day |
| `steps` | Steps (the higher number of my iPhone and Apple Watch) |
| `first_step_hour` | Hour of my first walk of the day (10.5 = 10:30) |
| `last_step_hour` | Hour of my last walk (25.0 = 01:00 at night) |
| `night_steps` | Steps between 00:00 and 04:00 |
| `headphone_min` | Minutes of headphone use |
| `headphone_dba` | Average headphone loudness (empty if no headphones that day) |
| `walking_speed` | Median walking speed (km/h) |
| `in_semester` | True if the day is in a semester |
| `weekend` | True if Saturday or Sunday |
| `exam_day` | True if I had an exam that day |
| `exam_window` | True if exam day or one of the 3 days before |
