"""
Day 3: Machine Learning Workflow
100 Days of Machine Learning - original practice code by Pururaj Chauhan.
Reference fork: https://github.com/Pururajchauhan/100-days-of-machine-learning
(original course material belongs to its original author; this code is my own)
"""

# Tiny rule-based vs learned-threshold comparison on synthetic study data.
hours = [1, 2, 3, 4, 5, 6, 7, 8]
passed = [0, 0, 0, 1, 1, 1, 1, 1]  # 1 = passed the test

# A fixed rule a human might write:
rule = lambda h: 1 if h >= 6 else 0

# A threshold "learned" from data: try every split, keep the most accurate.
best_t, best_acc = None, -1
for t in range(0, 10):
    acc = sum((1 if h >= t else 0) == p for h, p in zip(hours, passed)) / len(hours)
    if acc > best_acc:
        best_t, best_acc = t, acc

print("Topic: Machine Learning Workflow")
print("Fixed rule accuracy :", sum(rule(h) == p for h, p in zip(hours, passed)) / len(hours))
print("Learned threshold   :", best_t, "hours, accuracy:", best_acc)
print("Lesson: the learned rule fits the data better than the guessed rule.")
