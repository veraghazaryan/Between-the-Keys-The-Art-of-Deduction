# Between the Keys: Recognising Returning Typists From Keystroke Timing

Vera Ghazaryan · UFAR · December 16, 2026

## Introduction

Two people can type the same sentence at the same average speed and still use a keyboard differently. One may release a key before reaching for the next one. The other may hold both keys at once. Interval records these differences as sequences of times.

## Problem Statement

Can timing alone identify a returning account among people already enrolled? The model chooses one account from a fixed list. A visitor outside that list will still receive a guess.

## Objectives

The study compares three classifiers, measures how much accuracy changes on a return visit and checks which timing measurements contribute most. The notebook follows the end-to-end structure used by Bourke (n.d.).

## Data Sources

The multilingual Interval app recorded six English tasks per visit. A Supabase CSV contains 190 trials. A later JSON snapshot contains 347 trials. All 190 shared payloads match. Earlier cleaning of the additional 157 trials is undocumented, so a separate analysis uses the CSV alone. Both analyses use the same feature rules.

## Dataset Description

The expanded dataset contains 36 accounts with trials. Each row includes an account ID, session, order, task mode, event payload and upload time. The events record key presses and releases. The analysis uses neither written content nor key identity. No synthetic trials were added.

## Data Preprocessing

Matching trial keys and identical payloads identified 190 duplicates across exports. The notebook standardises task labels and checks session and order ranges. It pairs events by press ID and skips repeats and unmatched releases. Holds outside 5–1,000 ms are excluded to reduce accidental taps and stuck keys. Gaps above two seconds are capped to reduce the influence of interruptions. These cutoffs are practical assumptions.

## Eligible Accounts

Eleven unique trials had fewer than 40 usable presses. Requiring all six usable tasks on both visits retained 27 accounts and 324 tasks. Nonoverlapping blocks of 40 presses yielded 844 training and 777 test windows. Partial blocks were discarded. The raw-only analysis retained eight accounts and 465 windows. Windows from the same task are related observations.

## Exploratory Data Analysis

In the expanded training data, the median of window-level gaps rose from 229 ms during fast typing to 262 ms at normal speed and 359 ms during slow typing. Instructions affect pace, so absolute speed alone could be misleading. Median gap and flight time were strongly correlated (r = .978). Both depend on when the next key goes down.

## Machine Learning Methodology

For hold duration, press-to-press gap and release-to-press flight time, the model receives five percentiles and the standard deviation. The fraction of overlapping presses gives a nineteenth feature. Scikit-learn implements the classifiers and evaluation metrics (Pedregosa et al., 2011).

## Model Development

Each validation round leaves one task type out of session one. All windows from that task stay together. Scaling is fitted within each fold for logistic regression and nearest neighbours. The forest uses unscaled values. Inverse class weights help regression and the forest account for unequal numbers of windows. Each trial receives one prediction from its average class scores.

## Model Evaluation

Accuracy counts correct first guesses. Macro F1 averages class scores so that a frequently guessed account cannot dominate. Top-three accuracy measures shortlist usefulness. The first two metrics have equal weight in model selection. Top-three accuracy breaks ties.

## Model Comparison

Table 1 shows the six settings tested on the expanded first session. A linear model provides a fast baseline. Nearest neighbours can capture local similarities but depend on scale. A forest combines many trees and can capture interactions at a higher training cost.

|Setting|Accuracy|Macro F1|Top three|Seconds|
|---|---:|---:|---:|---:|
|Forest leaf=4|0.691|0.684|0.876|2.781|
|Forest leaf=1|0.679|0.677|0.895|3.602|
|Logistic C=1|0.648|0.641|0.901|0.234|
|Logistic C=0.1|0.605|0.589|0.895|0.188|
|KNN k=5|0.599|0.590|0.852|0.130|
|KNN k=15|0.574|0.548|0.858|0.109|

## Best Model Selection

The forest with a minimum of four samples per leaf ranked first by the combined score. Its 100% training accuracy fell to 69.1% on held-out tasks. This gap suggests overfitting. Logistic regression with C = 1 produced the strongest shortlist, making it a reasonable choice if three guesses mattered more than one.

## Model Interpretation

On the expanded return session, the forest correctly identified 83 of 162 trials (51.2%). It placed the correct account in the top three on 115 trials (71.0%). Macro F1 was .492. Uniform random first guesses would average 3.7%. Normal typing yielded 17 correct guesses out of 27. Slow typing yielded 11.

## Repeated Errors

All six P12 tasks were assigned to P05. Shuffling hold features together reduced accuracy by 34.6 percentage points on average across five repetitions. Shuffling flight features reduced it by 12.5 points. These changes measure model reliance. They cannot establish a biological cause.

## Conclusions

The model recognised some returning accounts across tasks, yet almost half of its first guesses were wrong. The raw-only forest selected a one-sample leaf minimum and scored 33/48 first guesses and 48/48 top-three guesses. Its random first-choice baseline is 12.5%. The smaller pool makes this an easier question. The difference between the two studies cannot be attributed to cleaning alone.

## Limitations

Two eligible IDs share a pseudonym. They may represent one person or two people. The study measures account recognition. It includes only participants who finished both visits with usable data. These participants may differ from those who stopped. Repeated trials within accounts limit the independence of the results.

## Live Experiment

The interface starts guessing after 40 completed presses. It refreshes the most recent block every five presses. These short samples differ from complete test trials. The displayed scores are uncalibrated and cannot verify identity.

## Future Work

Obtain the full original export and check duplicate registrations with the study owner. Collect a third session with controlled keyboard changes. Compare different window lengths inside validation and evaluate an unknown-person rejection rule on visitors excluded from training.

## References

Bourke, D. (n.d.). End-to-end heart disease classification [Jupyter notebook]. GitHub. https://github.com/mrdbourke/zero-to-mastery-ml/blob/master/section-3-structured-data-projects/end-to-end-heart-disease-classification.ipynb

Pedregosa, F., Varoquaux, G., Gramfort, A., Michel, V., Thirion, B., Grisel, O., Blondel, M., Prettenhofer, P., Weiss, R., Dubourg, V., Vanderplas, J., Passos, A., Cournapeau, D., Brucher, M., Perrot, M., & Duchesnay, É. (2011). Scikit-learn: Machine learning in Python. Journal of Machine Learning Research, 12, 2825–2830. https://jmlr.org/papers/v12/pedregosa11a.html