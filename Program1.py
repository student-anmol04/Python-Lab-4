#  NumPy Array Analyzer


import numpy as np


def main():
    n = int(input().strip())
    values = list(map(int, input().strip().split()))
    if len(values) != n:
        values = values[:n]

    arr = np.array(values, dtype=int)

    max_val = int(np.max(arr))
    min_val = int(np.min(arr))
    mean_val = float(np.mean(arr))
    odd_index_elements = arr[1::2]
    plus_five = arr + 5                 # Vectorized Addition

    print(f"Max: {max_val}")
    print(f"Min: {min_val}")
    print(f"Mean: {mean_val:.2f}")      # .2f for two decimal places
    print("Odd Index Elements:", " ".join(map(str, odd_index_elements)))
    print("Plus Five:", " ".join(map(str, plus_five)))


if __name__ == "__main__":
    main()



#                                                Sample Input/Output Pairs


# Sample 1

# Input
# n = 5
# arr = [10,20,30,40,50]

# Output
# Max: 50
# Min: 10
# Mean: 30.00
# Odd Index Elements: 20 40
# Plus Five: 15 25 35 45 55

# Sample 2 (With Negative Numbers and Zero)

# Input
# n = 6
# arr = [-10,0,15,-5,8,2]

# Output
# Max: 15
# Min: -10
# Mean: 1.67
# Odd Index Elements: 0 -5 2
# Plus Five: -5 5 20 0 13 7

# Sample 3 (Minimum Size n = 2)

# Input
# n = 2
# arr = [0,-4]

# Output
# Max: 0
# Min: -4
# Mean: -2.00
# Odd Index Elements: -4
# Plus Five: 5 1