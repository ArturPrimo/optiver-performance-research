import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

rows = []

with open("../data/edge.txt", "r") as file:
    for line in file:
        row = {}

        for field in line.strip().split("|"):
            key, value = field.split(":", 1)
            row[key.strip()] = value.strip()

        rows.append(row)

df = pd.DataFrame(rows)

#convert numerical columns
numeric_cols = [
    "seq", "clock", "buy_edge", "sell_edge",
    "best_edge", "potential_pnl"
]

df[numeric_cols] = df[numeric_cols].apply(pd.to_numeric)

print("dataframe shape:")
print(df.shape)
print("null counts")

print(df.isna().sum())

print("sequence repeated counts")
print(df["seq"].nunique())

print("max seq value:")
print(df["seq"].max())

print("symbol counts:")
print(df["symbol"].value_counts())

print("summary statistics")
print(df[["buy_edge", "sell_edge", "best_edge"]].describe())



opportunities = df[df["best_edge"] > 25].copy()
print("Total quotes:", len(df))
print("Profitable opportunities:", len(opportunities))
print("Opportunity frequency:", len(opportunities) / len(df))
print("Average gross edge:", opportunities["best_edge"].mean())