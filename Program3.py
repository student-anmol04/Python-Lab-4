#  Missing-Value Cleaning and Group Summary

import pandas as pd


def main():
    n = int(input().strip())
    records = []

    for _ in range(n):
        parts = input().strip().split()
        if not parts:
            continue
        category = parts[0]
        raw_value = parts[1]
        value = float("nan") if raw_value == "NA" else float(raw_value)
        records.append({"category": category, "value": value})

    df = pd.DataFrame(records, columns=["category", "value"])
    df["value"] = pd.to_numeric(df["value"], errors="coerce")

    missing_filled = int(df["value"].isna().sum())

    category_means = df.groupby("category")["value"].transform("mean")
    df["value"] = df["value"].fillna(category_means)

    df.to_csv("cleaned_data.csv", index=False)

    print(f"Missing Values Filled: {missing_filled}")
    for category in sorted(df["category"].unique()):
        avg_val = df.loc[df["category"] == category, "value"].mean()
        print(f"{category}: {avg_val:.2f}")


if __name__ == "__main__":
    main()



#                                                Sample Input/Output Pairs


# Sample 1 (Missing Values Filled by Category Mean)

# Input
# n = 5
# df = Sales 100
#      HR NA
#      Sales 200
#      HR 50
#      Sales NA

# Output
# Missing Values Filled: 2
# HR: 50.00
# Sales: 150.00

# Sample 2 (No Missing Values)

# Input
# n = 4
# df = Tech 80
#      Ops 60
#      Tech 100
#      Ops 90

# Output
# Missing Values Filled: 0
# Ops: 75.00
# Tech: 90.00

# Sample 3 (Fractional Values and Multiple Categories)

# Input
# n = 6
# # df = Books 12.5
#        Games NA
#        Books NA
#        Games 20
#        Art 30
#        Books 17.5

# Output
# Missing Values Filled: 2
# Art: 30.00
# Books: 15.00
# Games: 20.00