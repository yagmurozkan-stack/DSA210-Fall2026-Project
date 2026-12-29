# Exam Mode
## Do my phone and my credit card know when I have an exam?
**DSA210-Introduction to Data Science-Fall 2026- Yağmur Özkan**
> **Key findings in 30 seconds**
> - In my exam windows (exam day + 3 days before) I buy **33% more coffee** (1.59 vs 1.19 a day) and use my **headphones half as much**.
> - The coffee effect survives a causal adjustment for term and weekend (+0.40 coffees a day), **but it flipped in Fall 2026**, so it is not a fixed habit.
> - Coffee does not make me walk more. **Being on campus** drives both, and the real split in my year is campus days vs home days, not exam vs normal days.
> - Because of this, a model trained on my old terms can find only about 4 of 14 exam-window days in my new term.

![My year: weekly coffee and headphones with my exams](figures/overview.png)

**Slides:** [Exam_Mode_slides.pdf](Exam_Mode_slides.pdf)

## The idea
During exam weeks, it feels like my whole routine changes, not just how much I study. I think I buy more coffee, I walk less and I sleep at different times. In this project I want to check if this feeling is actually true, using my own data.

My main question is: **do exam periods leave a measurable mark on the daily data that my phone and my credit card collect about me?**

## Data sources (all of them are mine)
|Source|What I used| Time period|
|---|---|---|
|Credit card statements|Coffee purchases (Starbucks, Coffy, other cafes) | Dec 2025 - Nov 2026 |
| Apple Health (iPhone and Apple Watch) | Steps, time of my first and last steps of the day, steps at night, headphone use, walking speed | since 2018 (I used Dec 2025 - Nov 2026) |
| SUCourse announcements | Dates of my midterms and finals | Dec 2025 - Nov 2026 |

**How I collected the data:** My bank only gave my credit card statements as screenshots, so I used a text recognition tool to turn them into a table and checked the hard-to-read ones by hand. My Apple Health export was one 420 MB file, so I read it line by line in Python. I took my exam dates from SUCourse announcements. The raw data stays on my computer; the repo only has the daily tables in `data/processed/`. All health data comes from my own iPhone and Apple Watch. Some devices in the export show a different name, but they are all mine.

## Hypothesis
On exam days and the 3 days before them, **I buy more coffee** than on normal days during the semester.
I also looked at some other signals: number of steps, sleep pattern (time of first and last step), headphone use and walking speed.
## Plan
| # | Question | Method |
|---|---|---|
| Q1 | Which of my daily signals change during exam periods? | Permutation tests, correction for multiple testing |
| Q2 | Can a model guess if I am in an exam period just by looking at my daily data? | Classification models |
| Q3 | Do my days form natural groups without any labels? | Clustering, PCA |
| Q4 | Do exams really make me drink more coffee, or is it something else? | Causal inference (propensity score, IPW) |

## Q1: Which of my daily signals change during exams?

I compared exam-window days (exam day and the 3 days before) with normal semester days, using a randomization test.

| Signal | Exam window | Normal days | p-value |
|---|---|---|---|
| Coffees per day | 1.59 | 1.19 | 0.005 |
| Headphone minutes | 24.9 | 51.4 | 0.002 |
| Steps | 6,275 | 6,805 | 0.30 |

The surprise for me was headphones. I thought I would listen to more music while studying, but it went down by half. It is also the only result that stays significant after the Bonferroni correction.

![Q1 signals](figures/q1_signals.png)

Full analysis: [notebooks/01_Q1_exam_period_tests.ipynb](notebooks/01_Q1_exam_period_tests.ipynb)

## Q2: Can a model guess my exam days?

I trained models on my past two terms (Fall 2025 and Spring 2026) and tested them on my newest term (Fall 2026). I did not shuffle the days, because days around an exam look very similar and the test would be too easy.

| Model | Recall | F1 (test by time) | F1 (shuffled days) |
|---|---|---|---|
| Baseline (always "normal") | 0.00 | 0.00 | - |
| Logistic regression | 0.07 | 0.10 | 0.37 |
| k-NN (k = 15) | 0.29 | 0.31 | 0.48 |
| Decision tree (depth 6) | 0.29 | 0.30 | 0.49 |
| Random forest | 0.07 | 0.10 | 0.46 |

The baseline has 77% accuracy but finds no exam days, so I looked at recall and F1 instead. The best models find about 4 of my 14 exam-window days. With shuffled days all models look much better, but this is misleading. My answer: my data shows some signs of exams, but my old terms are not enough to predict a new term, partly because my coffee habit changed in Fall 2026.

![Q2 models](figures/q2_models.png)

Full analysis: [notebooks/02_Q2_classification.ipynb](notebooks/02_Q2_classification.ipynb)

## Q3: Do my days form natural groups?

Here I gave k-means only my daily signals, with no exam labels. The silhouette scores were low (around 0.2), so the groups are not very clean, but with k = 3 they are easy to describe:

| Cluster | Days | What kind of day | In semester |
|---|---|---|---|
| 0 | 155 | Campus day: almost 2 coffees, about 7,700 steps, bed around 1 am | 88% |
| 1 | 29 | Very active day: about 15,800 steps, many steps at night | 45% |
| 2 | 179 | Quiet day at home: almost no coffee, about 5,000 steps, bed before midnight | 40% |

The clusters match the semester (ARI 0.19) much more than exams (ARI 0.01). In the PCA picture, exam days do not form their own group. They sit inside the campus days. So the biggest difference in my life is campus vs home, not exam vs normal.

![Q3 PCA](figures/q3_pca.png)

Full analysis: [notebooks/03_Q3_clustering.ipynb](notebooks/03_Q3_clustering.ipynb)

## Q4: Do exams really make me drink more coffee?

Q1 only showed an association. Here I used the causal inference tools from the lecture (propensity score, weighting and an outcome model) to adjust for two confounders: the term (each term had a different number of exams and a different coffee habit) and the weekend (many midterms are on weekends). I did not adjust for being on campus, because exams bring me to campus, so it is part of the effect (a mediator).

| Method | Extra coffees per day in the exam window |
|---|---|
| Naive comparison | +0.40 |
| Weighting (IPW) | +0.40 |
| Outcome model | +0.39 |

After adjusting, the effect stays the same, so the term and the weekend do not explain my extra coffee. But it is not the same every term: +0.85 in Fall 2025, +0.52 in Spring 2026 and -0.25 in Fall 2026.

I also found a good warning example in my own data. In the semester, coffee days have almost twice as many steps, but in the breaks coffee days have fewer steps. So coffee does not make me walk. Being on campus drives both.

![Q4 estimates](figures/q4_estimates.png)

Full analysis: [notebooks/04_Q4_causal.ipynb](notebooks/04_Q4_causal.ipynb)

## Limitations

- I have only one year of data: 221 semester days and 26 exams. Some results could change with more data.
- My coffee count only sees card payments. Coffee I paid in cash or that a friend bought is missing.
- My exam window (exam day + 3 days before) is my own choice. A different window could give different numbers.
- The causal result is only as good as my confounders. Stress or how hard a course was could affect both exams and coffee, and I could not measure them.
- This is the data of one person (me), so the results are not true for students in general.
- Fall 2026 has only 5 exams and no finals yet (my data ends in late November), so the -0.25 for that term is a noisy estimate. It shows the effect was not there this term, not that it is reversed for sure.

## What I would do next

- Add sleep data from Apple Watch, to check if I really sleep less before exams.
- Try a different exam window (for example 7 days before) to see if the results change.
- Collect one more term to see if the Fall 2026 change in my coffee habit stays.

## How to run

1. Put your own raw files in `data/raw/` (they are not in this repo).
2. Run the scripts in `src/` in order (01 to 04). They make the tables in `data/processed/`.
3. Open the notebooks in `notebooks/` (I used Google Colab) and upload `daily_data.csv` before running them.


## Privacy
I did **not** upload my raw data (bank statements and the Apple Health export) to this repo. The repo only has cleaned daily summary tables.
