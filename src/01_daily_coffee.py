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
