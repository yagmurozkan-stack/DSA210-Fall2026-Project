# Exam Mode
### Do my phone and my credit card know when I have an exam?

**DSA 210 - Introduction to Data Science - Fall 2026 - Yağmur Özkan**

> This project is in progress. I will update this page as I go.

## The idea
During exam weeks, it feels like my whole routine changes, not just how much I study. I think I buy more coffee, I walk less, and I sleep at different times. In this project I want to check if this feeling is actually true, using my own data.

My main question is: **do exam periods leave a measurable mark on the daily data that my phone and my credit card collect about me?**

## Data sources (all of them are mine)
| Source | What I will use | Time period |
|---|---|---|
| Credit card statements | Coffee purchases (Starbucks, Coffy, other cafes) | Dec 2025 - Nov 2026 |
| Apple Health (iPhone and Apple Watch) | Steps, time of my first and last steps of the day, steps at night, headphone use, walking speed | since 2018 |
| SUCourse announcements | Dates of my midterms and finals | Dec 2025 - Nov 2026 |

## Hypothesis
On exam days and the 3 days before them, **I buy more coffee** than on normal days during the semester.

I will also look at some other signals to explore: number of steps, sleep pattern (time of first and last step), headphone use and walking speed.

## Plan
| # | Question | Method |
|---|---|---|
| Q1 | Which of my daily signals change during exam periods? | Permutation tests, correction for multiple testing |
| Q2 | Can a model guess if I am in an exam period just by looking at my daily data? | Classification models |
| Q3 | Do my days form natural groups without any labels? | Clustering, PCA |
| Q4 | Does coffee make me walk more, or is it just because I am on campus? | Causal inference |

## Privacy
I will **not** upload my raw data (bank statements and the Apple Health export) to this repo. The repo will only have cleaned daily summary tables.


# Raw personal data (bank statements, Apple Health export) is never uploaded
data/raw/
data/interim/
*.xml
*.docx
.DS_Store
__pycache__/
.ipynb_checkpoints/



data/processed/exam_dates.csv



"""
Step 1 - Count how many coffees I bought each day.

Input : data/raw/card_transactions.csv   (my credit card transactions, PRIVATE, not on GitHub)
Output: data/processed/daily_coffee.csv  (one row per day: date, coffee_count)

My bank only gave me my credit card statements as screenshots, so I first turned
them into a table with OCR (text recognition) and checked the small, hard-to-read
screenshots by hand. This script starts from that table.

My rules for what counts as coffee:
  - coffee:      Starbucks (SBX / SBUX), Coffy, and places with "coffee", "kahve",
                 "cafe" or "kafe" in their name
  - not coffee:  Küçük Ev, vending machines (otomat) and Simit Sarayı,
                 because I don't buy coffee there
  - not counted: "TAMI-ODEME / STARBUCKS" lines. These are top-ups to my Starbucks
                 app, not a coffee itself, so I don't know on which day I drank it.
"""
import pandas as pd

COFFEE_WORDS = ["SBX", "SBUX", "STARBUCKS", "COFFY", "COFFEE", "COFFE", "KAHVE", "KAFFEE",
                "LUNGO", "ESPRESSO", "CAFE", "KAFE", "CREMMA", "YADEM"]
NOT_COFFEE_WORDS = ["OTOMAT", "KUCUK EV", "KÜÇÜK EV", "SIMIT SARAYI", "TAMI", "TAMİ"]


def is_coffee(description):
    """True if the transaction is a coffee, by my rules above."""
    text = description.upper()
    for word in NOT_COFFEE_WORDS:
        if word in text:
            return False
    for word in COFFEE_WORDS:
        if word in text:
            return True
    return False


# 1. Read the table
df = pd.read_csv("data/raw/card_transactions.csv", parse_dates=["date"])

# 2. Label each transaction as coffee or not
df["is_coffee"] = df["description"].apply(lambda d: is_coffee(d))
print("Coffee purchases:", df["is_coffee"].sum())

# 3. Count coffees per day.
#    My statements start on 30 Nov 2025 and end on 27 Nov 2026.
#    resample("D") makes one row for every day, so days with no coffee get 0.
df = df[(df["date"] >= "2025-11-30") & (df["date"] <= "2026-11-27")]
daily = df.set_index("date")["is_coffee"].resample("D").sum()
daily = daily.rename("coffee_count").reset_index()

# 4. Save
daily.to_csv("data/processed/daily_coffee.csv", index=False)
print(daily.describe())
