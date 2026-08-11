"""
Optimal Cost Computation in Matrix Chain Multiplication
using Dynamic Programming.

Author: Academic Project
"""

def matrix_chain_order(dimensions):
    """
    dimensions = [p0, p1, ..., pn]

    Matrix Ai has dimensions:
        p[i-1] x p[i]

    Returns:
        minimum_cost, cost_table, split_table
    """
    n = len(dimensions) - 1

    if n <= 0:
        raise ValueError("At least one matrix is required.")

    # m[i][j] = minimum cost for Ai...Aj
    m = [[0] * (n + 1) for _ in range(n + 1)]

    # s[i][j] = split point producing the minimum cost
    s = [[0] * (n + 1) for _ in range(n + 1)]

    # Chain length
    for chain_length in range(2, n + 1):
        for i in range(1, n - chain_length + 2):
            j = i + chain_length - 1
            m[i][j] = float("inf")

            for k in range(i, j):
                cost = (
                    m[i][k]
                    + m[k + 1][j]
                    + dimensions[i - 1] * dimensions[k] * dimensions[j]
                )

                if cost < m[i][j]:
                    m[i][j] = cost
                    s[i][j] = k

    return m[1][n], m, s


def build_parenthesization(s, i, j):
    """Reconstruct the optimal parenthesization."""
    if i == j:
        return f"A{i}"

    k = s[i][j]

    left = build_parenthesization(s, i, k)
    right = build_parenthesization(s, k + 1, j)

    return f"({left} × {right})"


def print_table(table, n, title):
    """Print a DP table in a readable format."""
    print(f"\n{title}")
    print("-" * 60)

    header = ["i\\j"] + [str(j) for j in range(1, n + 1)]
    print("".join(f"{value:>10}" for value in header))

    for i in range(1, n + 1):
        row = [str(i)]
        for j in range(1, n + 1):
            value = table[i][j]
            if value == float("inf"):
                value = "∞"
            elif value == 0:
                value = "0"
            row.append(str(value))
        print("".join(f"{value:>10}" for value in row))


def get_dimensions():
    """Read matrix dimensions from the user."""
    while True:
        try:
            n = int(input("Enter number of matrices: "))
            if n < 1:
                print("Number of matrices must be at least 1.")
                continue
            break
        except ValueError:
            print("Please enter a valid integer.")

    dimensions = []

    print("\nEnter matrix dimensions.")
    print("Example: for A1 = 10 x 20, enter 10 20.")

    for i in range(1, n + 1):
        while True:
            try:
                rows, cols = map(
                    int,
                    input(f"A{i}: ").split()
                )

                if rows <= 0 or cols <= 0:
                    raise ValueError

                if i > 1 and rows != dimensions[-1]:
                    print(
                        f"Invalid dimension. A{i} must have {dimensions[-1]} rows "
                        "to be compatible with the previous matrix."
                    )
                    continue

                if i == 1:
                    dimensions.append(rows)

                dimensions.append(cols)
                break

            except ValueError:
                print(
                    "Enter two positive integers with compatible dimensions."
                )

    return dimensions


def main():
    print("=" * 65)
    print("  MATRIX CHAIN MULTIPLICATION - DYNAMIC PROGRAMMING")
    print("=" * 65)

    dimensions = get_dimensions()

    minimum_cost, cost_table, split_table = matrix_chain_order(dimensions)
    n = len(dimensions) - 1

    optimal_order = build_parenthesization(split_table, 1, n)

    print("\n" + "=" * 65)
    print("RESULT")
    print("=" * 65)

    print(f"Dimension array: {dimensions}")
    print(f"Minimum scalar multiplications: {minimum_cost}")
    print(f"Optimal parenthesization: {optimal_order}")

    print_table(cost_table, n, "DP COST TABLE")
    print_table(split_table, n, "OPTIMAL SPLIT TABLE")

    print("\nComplexity:")
    print("Time  : O(n^3)")
    print("Space : O(n^2)")


if __name__ == "__main__":
    main()
