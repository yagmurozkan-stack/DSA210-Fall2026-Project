# Notebooks

I ran all notebooks in Google Colab. Upload `daily_data.csv` from `data/processed/` before running them.

| Notebook | Question | Main tools |
|---|---|---|
| `01_Q1_exam_period_tests.ipynb` | Which of my daily signals change during exams? | Randomization test, Bonferroni, t-test, chi-square |
| `02_Q2_classification.ipynb` | Can a model guess my exam days? | Dummy baseline, logistic regression, k-NN, decision tree, random forest |
| `03_Q3_clustering.ipynb` | Do my days form natural groups? | k-means, silhouette, ARI, PCA |
| `04_Q4_causal.ipynb` | Do exams really make me drink more coffee? | Propensity score, IPW, outcome model |
| `05_overview_figure.ipynb` | Makes the summary figure for the README | resample, matplotlib (also needs `exam_dates.csv`) |
