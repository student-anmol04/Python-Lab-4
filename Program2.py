#  Pandas Filtering and Sorting

import pandas as pd


def main():
    n = int(input().strip())
    records = []

    for _ in range(n):
        parts = input().strip().split()
        if not parts:
            continue
        name = parts[0]
        marks = float(parts[1])
        attendance = float(parts[2])
        records.append({
            "name": name,
            "marks": marks,
            "attendance": attendance,
        })

    df = pd.DataFrame(records, columns=["name", "marks", "attendance"])

    eligible = df[(df["marks"] >= 60) & (df["attendance"] >= 75)].copy()

    if eligible.empty:
        print("No Eligible Students")
        return

    eligible = eligible.sort_values(
        by=["marks", "name"],
        ascending=[False, True],
        kind="mergesort",
    )

    for _, row in eligible.iterrows():
        marks_str = f"{int(row['marks'])}" if float(row["marks"]).is_integer() else f"{row['marks']}"
        att_str = f"{int(row['attendance'])}" if float(row["attendance"]).is_integer() else f"{row['attendance']}"
        print(f"{row['name']} {marks_str} {att_str}")

    print(f"Total Eligible: {len(eligible)}")


if __name__ == "__main__":
    main()



#                                                Sample Input/Output Pairs


# Sample 1 (Eligible Students)

# Input
# n = 4
# df = Asha 85 90
#      Rohan 55 80
#      Meera 72 74
#      Vikram 60 75

# Output
# Eligible = Asha 85 90
#            Vikram 60 75
# Total Eligible: 2

# Sample 2 (No Eligible Students)

# Input
# n = 3
# df = Karan 59 95
#      Neha 80 70
#      Ananya 40 50

# Output
# No Eligible Students

# Sample 3 (Sorted Alphabetically by Name on Ties)

# Input
# n = 5
# df = Zoya 88 82
#      Aarav 88 91
#      Kabir 92 78
#      Nisha 88 75
#      Dev 70 85

# Output
# Kabir 92 78
# Aarav 88 91
# Nisha 88 75
# Zoya 88 82
# Dev 70 85
# Total Eligible: 5