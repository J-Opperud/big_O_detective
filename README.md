README

# Pair Sum Benchmark: O(n²) vs O(n)

## Description
This program compares two different approaches for counting pairs of numbers in a list that add up to a target value.

- **Nested Loop Approach:** Checks every possible pair using two loops. This approach has a time complexity of **O(n²)**.
- **Set Approach:** Uses a set to store previously seen numbers and quickly find matching pairs. This approach has a time complexity of **O(n)**.

## How It Works
The program:
1. Creates lists of different sizes (1,000, 5,000, and 10,000 values).
2. Randomly shuffles the data.
3. Benchmarks both algorithms using `time.perf_counter()`.
4. Displays the runtime comparison.

## Purpose
This project demonstrates how choosing the right data structure can improve algorithm efficiency and shows the practical difference between **O(n²)** and **O(n)** solutions.