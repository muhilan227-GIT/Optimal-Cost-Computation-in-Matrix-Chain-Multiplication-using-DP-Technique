# Optimal Cost Computation in Matrix Chain Multiplication using DP

## 1. Project Overview

This project demonstrates **Matrix Chain Multiplication (MCM)** using the **Dynamic Programming (DP)** technique.

The goal is not to multiply the matrices themselves, but to determine the **most efficient order of multiplication** so that the total number of scalar multiplications is minimized.

For matrices:

- A1: p0 × p1
- A2: p1 × p2
- ...
- An: p(n-1) × pn

the problem is to find the parenthesization that produces the minimum multiplication cost.

## 2. Problem Statement

Given a chain of compatible matrices, find:

1. The minimum number of scalar multiplications required.
2. The optimal parenthesization/order of multiplication.

### Example

For matrices:

- A1 = 10 × 20
- A2 = 20 × 30
- A3 = 30 × 40
- A4 = 40 × 30

The dimension array is:

```text
P = [10, 20, 30, 40, 30]
```

The program computes the minimum multiplication cost and the corresponding parenthesization.

## 3. Why Dynamic Programming?

A chain of matrices can be parenthesized in many different ways.

For `n` matrices, the number of possible parenthesizations is the `(n-1)`th Catalan number, which grows rapidly.

Many subproblems are repeated. Dynamic Programming avoids recomputing them by storing previously calculated results.

The DP solution uses:

- **Optimal substructure**
- **Overlapping subproblems**

## 4. DP Recurrence

Let:

```text
m[i][j] = minimum cost of multiplying matrices Ai through Aj
```

Base case:

```text
m[i][i] = 0
```

because a single matrix requires no multiplication.

For `i < j`:

```text
m[i][j] = min(
    m[i][k] + m[k+1][j] + p[i-1] × p[k] × p[j]
)
```

where:

```text
i ≤ k < j
```

A second table `s[i][j]` stores the value of `k` that gives the minimum cost. This is used to reconstruct the optimal parenthesization.

## 5. Algorithm

1. Read the matrix dimensions.
2. Create a DP cost table `m`.
3. Create a split table `s`.
4. Set the diagonal of `m` to zero.
5. Consider chains of length 2, 3, ..., n.
6. Try every possible split point `k`.
7. Calculate the multiplication cost for each split.
8. Store the minimum cost and its split position.
9. Reconstruct the optimal parenthesization using the split table.
10. Display the minimum cost and optimal order.

## 6. Complexity

| Resource | Complexity |
|---|---|
| Time | O(n³) |
| Space | O(n²) |

The cubic time complexity comes from considering:

- chain length
- starting position
- split position

The quadratic space complexity comes from the two `n × n` DP tables.

## 7. Project Structure

```text
matrix_chain_multiplication_project/
│
├── README.md
├── matrix_chain.py
└── index.html
```

## 8. Running the Python Program

Make sure Python 3 is installed.

Run:

```bash
python matrix_chain.py
```

The program accepts matrix dimensions interactively.

Example:

```text
Enter number of matrices: 4
Enter dimensions:
A1: 10 x 20
A2: 20 x 30
A3: 30 x 40
A4: 40 x 30
```

The program then displays:

- Dimension array
- DP cost table
- Optimal split table
- Minimum multiplication cost
- Optimal parenthesization

## 9. Running the Web Application

Simply open:

```text
index.html
```

in a modern web browser.

No server or external library is required.

The web interface allows you to:

- Enter matrix dimensions
- Generate the matrix chain
- Compute the optimal cost
- View the DP cost table
- View the optimal parenthesization
- See the algorithm's complexity

## 10. Important Concept

Matrix multiplication is associative:

```text
(A × B) × C = A × (B × C)
```

but the **number of scalar multiplications can be very different**.

For example, if:

```text
A = 10 × 100
B = 100 × 5
C = 5 × 50
```

then:

```text
(A × B) × C
```

costs:

```text
10 × 100 × 5 + 10 × 5 × 50
= 5000 + 2500
= 7500
```

while:

```text
A × (B × C)
```

costs:

```text
100 × 5 × 50 + 10 × 100 × 50
= 25000 + 50000
= 75000
```

Therefore, choosing the correct parenthesization can dramatically reduce computation.

## 11. Applications

Matrix Chain Multiplication is useful in:

- Compiler optimization
- Scientific computing
- Computer graphics
- Machine learning
- Database query optimization
- Computer vision
- Numerical computation
- Optimization systems

## 12. Educational Objective

After completing this project, students should understand:

- Matrix multiplication cost
- Optimal parenthesization
- Dynamic Programming
- Optimal substructure
- Overlapping subproblems
- DP table construction
- Time and space complexity

## 13. License

This project is intended for educational and academic use.
