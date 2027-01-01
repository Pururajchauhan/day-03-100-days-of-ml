# Day 3: Machine Learning Workflow

Part of my 100 Days of Machine Learning learning journal. These are my own
study notes and practice code for this day, written in my own words.

## What this topic is about

Today is about the full journey from a problem statement to a deployed, monitored model. The goal is to understand the idea well enough to
explain it simply, use it in code, and know where it fits in a real machine
learning project. Small, correct examples matter more than memorised
definitions, so the practice file builds the core idea step by step on
synthetic data and prints the result.

## Key concepts

- Data, features, and labels
- Training versus inference
- Generalisation to unseen data
- Why evaluation must use held-out data
- How machine learning workflow connects to the days before and after it in this journal

## Worked example

Example: predicting house prices from area and rooms is supervised regression, because every training house already has a known price label.

## Practice file

`practice.py` contains an original, runnable Python demo for this topic.
It creates small synthetic data, applies the main idea of machine learning workflow,
and prints the output so the result can be checked by running:

```bash
python practice.py
```

## Source credit

Learning reference (my fork): https://github.com/Pururajchauhan/100-days-of-machine-learning
The original course material belongs to its original author. The notes and
code in this repository are my own original practice, not copied material.
