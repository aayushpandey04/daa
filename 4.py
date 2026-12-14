
def knapsack_dp():
    n = int(input("Enter number of items: "))

    if n <= 0:
        print("Please enter a positive number of items.")
        return

    weights = []
    values = []

    print("\nEnter weight and value (profit) for each item separated by space:")

    for i in range(n):
        w, v = map(int, input(f"Item {i+1}: ").split())

        if w <= 0 or v < 0:
            print("Weight must be positive and value cannot be negative.")
            return

        weights.append(w)
        values.append(v)

    W = int(input("\nEnter maximum capacity of knapsack: "))

    if W < 0:
        print("Capacity cannot be negative.")
        return

    dp = [[0 for _ in range(W + 1)] for _ in range(n + 1)]

    for i in range(1, n + 1):
        for w in range(W + 1):
            if weights[i - 1] <= w:
                include = values[i - 1] + dp[i - 1][w - weights[i - 1]]
                exclude = dp[i - 1][w]
                dp[i][w] = max(include, exclude)
            else:
                dp[i][w] = dp[i - 1][w]

    print("\nMaximum profit that can be obtained:", dp[n][W])


if __name__ == "__main__":
    knapsack_dp()
