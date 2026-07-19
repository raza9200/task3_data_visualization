from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

BASE = Path(__file__).resolve().parent
DATA = BASE / "data" / "books.csv"
OUTDIR = BASE / "data" / "figures"

sns.set_style("whitegrid")
plt.rcParams["figure.autolayout"] = True


def main():
    df = pd.read_csv(DATA)

    fig, ax = plt.subplots(figsize=(8, 5))
    sns.histplot(df["price_gbp"], bins=30, kde=True, ax=ax, color="#4C72B0")
    ax.set_title("Distribution of Book Prices (GBP)")
    ax.set_xlabel("Price (GBP)")
    ax.set_ylabel("Number of books")
    fig.savefig(f"{OUTDIR}/price_distribution.png", dpi=120)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(7, 5))
    order = sorted(df["rating"].dropna().unique())
    sns.countplot(x="rating", data=df, order=order, ax=ax, hue="rating", palette="viridis", legend=False)
    ax.set_title("Rating Distribution")
    ax.set_xlabel("Rating (stars)")
    ax.set_ylabel("Number of books")
    fig.savefig(f"{OUTDIR}/rating_distribution.png", dpi=120)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(8, 5))
    sns.boxplot(x="rating", y="price_gbp", data=df, ax=ax, hue="rating",
                 palette="Set2", order=order, legend=False)
    ax.set_title("Price by Rating")
    ax.set_xlabel("Rating (stars)")
    ax.set_ylabel("Price (GBP)")
    fig.savefig(f"{OUTDIR}/price_by_rating.png", dpi=120)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(7, 5))
    df["in_stock"].value_counts().plot.pie(
        autopct="%1.1f%%", ax=ax, colors=["#55A868", "#C44E52"], startangle=90
    )
    ax.set_title("Stock Availability")
    ax.set_ylabel("")
    fig.savefig(f"{OUTDIR}/stock_availability.png", dpi=120)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(8, 5))
    price_by_rating = df.groupby("rating")["price_gbp"].mean().reindex(order)
    sns.barplot(x=price_by_rating.index, y=price_by_rating.values, ax=ax, hue=price_by_rating.index, palette="mako", legend=False)
    ax.set_title("Average Price by Rating")
    ax.set_xlabel("Rating (stars)")
    ax.set_ylabel("Average price (GBP)")
    fig.savefig(f"{OUTDIR}/avg_price_by_rating.png", dpi=120)
    plt.close(fig)

    print("Charts saved to", OUTDIR)


if __name__ == "__main__":
    main()
