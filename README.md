# Exam Mode
## Do my phone and my credit card know when I have an exam?
**DSA210-Introduction to Data Science-Fall 2026- Yağmur Özkan**
>This project is in progress. I will update this page as I go.

## The idea
During exam weeks, it feels like my whole routine changes, not just how much I study. I think I buy more coffee, I walk less and I sleep at different times. In this project I want to check if this feeling is actually true, using my own data.

My main question is: **do exam periods leave a measurable mark on the daily data that my phone and my credit card collect about me?**

## Data sources (all of them are mine)
|Source|What I will use| Time period|
|---|---|---|
|Credit card statements|Coffee purchases (Starbucks, Coffy, other cafes) | Dec 2025 - Nov 2026 |
| Apple Health (iPhone and Apple Watch) | Steps, time of my first and last steps of the day, steps at night, headphone use, walking speed | since 2018 |
| SUCourse announcements | Dates of my midterms and finals | Dec 2025 - Nov 2026 |

**How I collected the data:** My bank only gave my credit card statements as screenshots, so I turned them into a table using OCR (text recognition, which we did not cover in class) and checked the small, hard-to-read screenshots by hand. My Apple Health export was one 420 MB file, so I read it line by line in Python. I took my exam dates from SUCourse announcements. The raw data stays on my computer; the repo only has the daily tables in `data/processed/`. All health data comes from my own iPhone and Apple Watch. Some devices in the export show a different name, but they are all mine.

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
## First results (Q1)

I compared exam-window days (exam day and the 3 days before) with normal semester days, using a randomization test.

| Signal | Exam window | Normal days | p-value |
|---|---|---|---|
| Coffees per day | 1.59 | 1.19 | 0.005 |
| Headphone minutes | 24.9 | 51.4 | 0.002 |
| Steps | 6,275 | 6,805 | 0.30 |

The surprise for me was headphones. I thought I would listen to more music while studying, but it went down by half. It is also the only result that stays significant after the Bonferroni correction.

![Q1 signals](figures/q1_signals.png)

Full analysis: [notebooks/01_Q1_exam_period_tests.ipynb](notebooks/01_Q1_exam_period_tests.ipynb)


## Privacy
I will **not** upload my raw data (bank statements and the Apple Health export) to this repo. The repo will only have cleaned daily summary tables.
