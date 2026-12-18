"""
Step 3 - Turn my Apple Health records into one row per day.

Input : data/interim/health_records.csv   (from step 2, PRIVATE)
Output: data/processed/daily_health.csv   (one row per day)

My day starts at 04:00, not at midnight. If I walk home at 01:30, that still
belongs to the day before, because I had not gone to sleep yet.

Columns I make for each day:
  steps           : number of steps. My iPhone and my Apple Watch sometimes count the
                    same steps, so I take the device with the higher total that day.
  first_step_hour : time of my first real movement (more than 15 steps), a guess for when I woke up
  last_step_hour  : time of my last real movement, a guess for when I went to bed
                    (can be more than 24: 25.5 means 01:30 at night)
  night_steps     : steps between 00:00 and 04:00
  headphone_min   : minutes I listened to something with headphones
  headphone_dba   : how loud it was on average (decibels)
  walking_speed   : my typical (median) walking speed that day, km/h
"""
import pandas as pd

df = pd.read_csv("data/interim/health_records.csv", parse_dates=["start", "end"])

# Move every record 4 hours back, so a day goes from 04:00 to 04:00
df["day"] = df["start"] - pd.Timedelta(hours=4)

steps = df[df["kind"] == "steps"]
headphone = df[df["kind"] == "headphone"].copy()
speed = df[df["kind"] == "walking_speed"]

# 1. Steps: total per device per day, then the bigger device
per_device = {}
for device in steps["source"].unique():
    one = steps[steps["source"] == device]
    per_device[device] = one.set_index("day")["value"].resample("D").sum()
daily = pd.DataFrame(per_device).max(axis=1).rename("steps").to_frame()

# 2. First and last real movement of the day, in hours after midnight
moving = steps[steps["value"] >= 15].set_index("day")
first = moving["start"].resample("D").min()
last = moving["end"].resample("D").max()
daily["first_step_hour"] = (first - first.index) / pd.Timedelta(hours=1)
daily["last_step_hour"] = (last - last.index) / pd.Timedelta(hours=1)

# 3. Steps at night (00:00 - 04:00)
night = steps[steps["hour"] < 4].set_index("day")["value"].resample("D").sum()
daily["night_steps"] = night

# 4. Headphones: total minutes and average loudness (weighted by minutes)
headphone["minutes"] = (headphone["end"] - headphone["start"]) / pd.Timedelta(minutes=1)
headphone["loud_x_min"] = headphone["value"] * headphone["minutes"]
hp = headphone.set_index("day")[["minutes", "loud_x_min"]].resample("D").sum()
daily["headphone_min"] = hp["minutes"]
daily["headphone_dba"] = hp["loud_x_min"] / hp["minutes"]

# 5. Walking speed: median of the day
daily["walking_speed"] = speed.set_index("day")["value"].resample("D").median()

# Days with no headphone or night steps record mean 0, not "missing"
daily["night_steps"] = daily["night_steps"].fillna(0)
daily["headphone_min"] = daily["headphone_min"].fillna(0)

daily = daily.round(2).rename_axis("date").reset_index()
daily.to_csv("data/processed/daily_health.csv", index=False)
print(daily.describe())
