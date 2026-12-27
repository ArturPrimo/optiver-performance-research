import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("../data/microstructure.txt")

df["interarrival"] = df["interarrival"].replace(-1, np.nan)

print(df.shape)

df.head()

#best trading direction
df["side"] = np.where(
    df["buy_edge"] > df["sell_edge"], "buy", "sell"
)

#q on the selected side
df["best_qty"] = np.where(
    df["side"] == "buy", df["ask_qty"], df["bid_qty"]
)

#edge on the selected side
df["best_unit_edge"] = np.where(
    df["side"] == "buy",
    df["buy_unit_edge"],
    df["sell_unit_edge"]
)

#opp that cover fee assuming full execution
df["opportunity"] = df["best_edge"] > 25
df["relative_spread"] = df["spread"] / df["midprice"]
df["abs_mispricing"] = df["mispricing"].abs()

opp = df[df["opportunity"]].copy()

summary = df.groupby("symbol").agg(
    quotes=("seq", "count"),
    opportunities=("opportunity", "sum"),
    opportunity_rate=("opportunity", "mean"),
    mean_edge=("best_edge", "mean"),
    median_edge=("best_edge", "median"),
    mean_spread=("spread", "mean"),
    mean_relative_spread=("relative_spread", "mean"),
    mean_quantity=("best_qty", "mean")
)

summary["opportunity_rate"] *= 100

summary.round(3)


#opportunities that cover the fee
opp.groupby("symbol").agg(
    opportunities=("seq", "count"),
    mean_edge=("best_edge", "mean"),
    median_edge=("best_edge", "median"),
    std_edge=("best_edge", "std"),
    max_edge=("best_edge", "max"),
    total_available_edge=("best_edge", "sum")
).round(2)

plt.figure(figsize=(9, 5))

sns.barplot(
    data=summary.reset_index(),
    x="symbol",
    y="opportunity_rate"
)

plt.xlabel("Symbol")
plt.ylabel("Opportunity Rate (%)")
plt.title("Potentially Profitable Opportunities by Symbol")

plt.show()


plt.figure(figsize=(10, 5))

sns.barplot(
    data=opp,
    x="symbol",
    y="best_edge"
)

plt.xlabel("Symbol")
plt.ylabel("Gross Edge ($)")
plt.title("Opportunity Edge Distribution by Symbol")

plt.show()

#buy vs sell dist.
side_summary = pd.crosstab(
    opp["symbol"],
    opp["side"],
    normalize="index"
) * 100

side_summary.round(2)

side_summary.plot(
    kind="bar",
    stacked=True,
    figsize=(9, 5)
)

plt.ylabel("Percentage of Opportunities")
plt.title("Buy vs. Sell Opportunities by Symbol")
plt.xticks(rotation=0)

plt.show()


#analysis of spreads to gross edge:

variables = [
    "spread",
    "relative_spread",
    "best_edge",
    "best_unit_edge",
    "abs_mispricing"
]

df[variables].corr(method="pearson").round(3)

df[variables].corr(method="spearman").round(3)


for symbol, group in df.groupby("symbol"):
    print(symbol)
    print(group[variables].corr(method="spearman").round(3))
    print()


sns.relplot(
    data=df,
    x="relative_spread",
    y="best_edge",
    col="symbol",
    col_wrap=2,
    alpha=0.3,
    facet_kws={"sharey": False}
)

plt.show()