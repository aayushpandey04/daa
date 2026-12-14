
def fractional_knapsack():
    n = int(input("Enter number of items: "))

    if n <= 0:
        print("Please enter a positive number of items.")
        return

    weights = []
    values = []

    print("\nEnter weight and value for each item (separated by space):")

    for i in range(n):
        w, v = map(float, input(f"Item {i+1}: ").split())

        if w <= 0 or v < 0:
            print("Weight must be positive and value cannot be negative.")
            return

        weights.append(w)
        values.append(v)

    capacity = float(input("\nEnter knapsack capacity: "))

    if capacity < 0:
        print("Capacity cannot be negative.")
        return

    res = 0.0
    items = sorted(zip(weights, values), key=lambda x: x[1] / x[0], reverse=True)

    print("\nItem selection process:")

    for weight, value in items:
        if capacity <= 0:
            break

        if weight <= capacity:
            res += value
            capacity -= weight
            print(f"Took full item (weight={weight}, value={value})")
        else:
            res += capacity * (value / weight)
            print(f"Took {capacity} weight fraction of item (weight={weight}, value={value})")
            capacity = 0

    print(f"\nMaximum value in knapsack = {res:.2f}")


if __name__ == "__main__":
    fractional_knapsack()
