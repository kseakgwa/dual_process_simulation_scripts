# -*- coding: utf-8 -*-
"""
Created on Mon Nov 24 02:43:23 2025

@author: 34346
"""# Simple dual-process simulation in Python
# This code simulates N trials where a fast, heuristic System 1 (S1) makes an initial decision.
# A slower, more accurate System 2 (S2) may or may not engage depending on S1's confidence
# and available cognitive resources. We record decisions, whether S2 engaged, accuracy, and RTs.
#
# The code will:
# - simulate trials
# - produce a summary table (displayed)
# - plot: 1) bar chart of accuracies (S1-only vs final), 2) histogram of reaction times
#
# You can tweak parameters at the top to explore different regimes.

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# PARAMETERS (change these to experiment)
N = 2000
p_true_1 = 0.5            # probability the correct answer is "1" vs "0"
s1_accuracy = 0.75        # probability S1 is correct when it responds
s2_accuracy = 0.95        # probability S2 is correct if it engages
s1_rt_mean = 0.25         # mean RT for S1 (seconds)
s1_rt_sd = 0.06
s2_rt_mean = 1.2          # extra time if S2 engages (added to S1 RT or standalone)
s2_rt_sd = 0.25

# Metacognition: how often S1 feels confident depending on whether it's actually correct
p_confident_if_correct = 0.9
p_confident_if_incorrect = 0.25

# Probability S2 engages depends on baseline, S1 confidence, and available resources
s2_base_engage = 0.6      # baseline propensity for S2 to consider engaging
resource_level = 0.7      # cognitive resource level (0 = exhausted, 1 = plentiful)
# We'll compute p_engage = s2_base_engage * resource_level * (1 - s1_confidence_adjusted)
# so if S1 feels confident, p_engage declines.

np.random.seed(42)

# Storage
records = []

for t in range(N):
    # ground truth
    true = 1 if np.random.rand() < p_true_1 else 0
    # you would want to separate this out as part of the enviroment/task the agent is confronted with
    # System 1 decision (binary)
    s1_correct = np.random.rand() < s1_accuracy
    if s1_correct:
        s1_choice = true
    else:
        s1_choice = 1 - true  # incorrect
        # print(s1_)

    # S1 confidence (metacognitive feeling) probabilistically related to correctness
    if s1_correct:
        s1_confident = np.random.rand() < p_confident_if_correct
    else:
        s1_confident = np.random.rand() < p_confident_if_incorrect

    # Probability S2 engages
    p_engage = s2_base_engage * resource_level * (1.0 - float(s1_confident))
    # small floor so S2 sometimes engages even if S1 confident (optional)
    p_engage = min(max(p_engage, 0.01), 0.99)

    s2_engaged = np.random.rand() < p_engage

    # Reaction times
    s1_rt = max(0.01, np.random.normal(s1_rt_mean, s1_rt_sd))
    if s2_engaged:
        # if S2 engages, add S2 deliberation time
        s2_rt = max(0.05, np.random.normal(s2_rt_mean, s2_rt_sd))
        total_rt = s1_rt + s2_rt
        # S2 decides with higher accuracy (but may still err)
        s2_correct = np.random.rand() < s2_accuracy
        if s2_correct:
            final_choice = true
        else:
            final_choice = 1 - true
        final_by = "S2"
    else:
        total_rt = s1_rt
        final_choice = s1_choice
        final_by = "S1"

    final_correct = (final_choice == true)

    records.append({
        "trial": t+1,
        "true": true,
        "s1_choice": s1_choice,
        "s1_correct": s1_correct,
        "s1_confident": s1_confident,
        "p_engage": p_engage,
        "s2_engaged": s2_engaged,
        "final_choice": final_choice,
        "final_by": final_by,
        "final_correct": final_correct,
        "s1_rt": s1_rt,
        "total_rt": total_rt
    })

df = pd.DataFrame.from_records(records)

# Summary statistics
summary = {}
summary['N'] = N
summary['S1 accuracy (if taken alone)'] = df['s1_correct'].mean()
summary['Final accuracy (after possible S2)'] = df['final_correct'].mean()
summary['Proportion S2 engaged'] = df['s2_engaged'].mean()
summary['Mean total RT (s)'] = df['total_rt'].mean()
summary_df = pd.DataFrame.from_dict(summary, orient='index', columns=['value'])

# Display a small sample + summary
from caas_jupyter_tools import display_dataframe_to_user
display_dataframe_to_user("Simulation sample (first 30 trials)", df.head(30))
display_dataframe_to_user("Summary statistics", summary_df)

# PLOTTING: 1) bar chart of accuracies; 2) histogram of RTs.
plt.figure(figsize=(6,4))
accs = [summary['S1 accuracy (if taken alone)'], summary['Final accuracy (after possible S2)']]
labels = ["S1 (alone)", "Final decision"]
plt.bar(labels, accs)
plt.ylim(0,1)
plt.title("Accuracy: S1 alone vs Final decision")
plt.ylabel("Proportion correct")
plt.tight_layout()
plt.show()

plt.figure(figsize=(6,4))
plt.hist(df['total_rt'], bins=40)
plt.title("Histogram of total reaction times")
plt.xlabel("RT (seconds)")
plt.ylabel("Count")
plt.tight_layout()
plt.show()

# Also show how final decisions were distributed by who decided
by_counts = df['final_by'].value_counts(normalize=True)
by_counts_df = by_counts.rename_axis('Decider').reset_index(name='proportion')
display_dataframe_to_user("Who produced the final decision", by_counts_df)

# Save the full simulated dataset to /mnt/data for download if user wants it
csv_path = "/mnt/data/dual_process_simulation.csv"
df.to_csv(csv_path, index=False)

csv_path



