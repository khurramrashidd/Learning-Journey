# Count of Smaller Numbers After Self

Python solution for the **Count of Smaller Numbers After Self** problem using a **Binary Indexed Tree (Fenwick Tree)** and **Coordinate Compression**.

---

## Approach

The solution processes the array from **right to left** while maintaining element frequencies in a Fenwick Tree.

Since values may be negative or sparse, **coordinate compression** is used to map numbers into a compact range.

For each element:

1. Find its compressed rank.
2. Query the Fenwick Tree for the count of smaller ranks.
3. Update the tree with the current rank.

---

## Complexity

| Metric | Complexity |
| ------ | ---------- |
| Time   | O(N log N) |
| Space  | O(N)       |

---

## Example

```python
nums = [5, 2, 6, 1]

Output:
[2, 1, 1, 0]
```

---

## Features

* Fenwick Tree (Binary Indexed Tree)
* Coordinate Compression
* Handles Negative Values
* Handles Duplicate Values
* O(N log N) Solution

---

## Run

```bash
python solution.py
```

---

## Test Cases Covered

* Standard arrays
* Duplicate values
* Negative numbers
* Increasing sequences
* Decreasing sequences
* Empty input

---

## License

MIT License
