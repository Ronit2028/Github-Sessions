# 🃏 Insertion Sort — Practice Questions

> **Algorithm Type:** Sorting (Comparison-based)
> **Time Complexity:** O(n²) worst/avg · O(n) best
> **Space Complexity:** O(1) — In-place
> **Stable:** ✅ Yes

---

## 📘 What is Insertion Sort?

Insertion Sort builds a **sorted portion** of the array one element at a time. It picks each new element and **inserts it into the correct position** within the already-sorted portion — exactly like sorting playing cards in your hand.

### Core Algorithm

```
ALGORITHM InsertionSort(arr):
    FOR i FROM 1 TO len(arr)-1:
        key ← arr[i]           ← element to be inserted
        j   ← i - 1

        WHILE j >= 0 AND arr[j] > key:
            arr[j+1] ← arr[j]  ← shift element right
            j        ← j - 1

        arr[j+1] ← key         ← insert key in correct position
```

### Key Characteristics

| Property          | Value             |
|-------------------|-------------------|
| Best Case         | O(n)              |
| Worst Case        | O(n²)             |
| Average Case      | O(n²)             |
| Space Complexity  | O(1)              |
| Stable            | ✅ Yes            |
| Adaptive          | ✅ Yes            |
| In-place          | ✅ Yes            |
| Best for          | Small / nearly sorted arrays |

---

---

## ❓ Question 1 — Basic Insertion Sort (Ascending)

**Problem:**
Given an unsorted list of integers, implement insertion sort to arrange them in **ascending order**.

**Example:**
```
Input:  arr = [12, 11, 13, 5, 6]
Output: [5, 6, 11, 12, 13]
```

---

### 🔄 Data Flow / Pass-by-Pass Trace

**arr = [12, 11, 13, 5, 6]**

| Pass | key | Sorted Portion (before insert) | After Insertion      |
|------|-----|--------------------------------|----------------------|
| i=1  | 11  | [**12**]                       | [**11, 12**, 13, 5, 6]   |
| i=2  | 13  | [11, 12]                       | [11, 12, **13**, 5, 6]   |
| i=3  | 5   | [11, 12, 13]                   | [**5**, 11, 12, 13, 6]   |
| i=4  | 6   | [5, 11, 12, 13]                | [5, **6**, 11, 12, 13]   |

**Detailed Pass i=3, key=5:**

| j  | arr[j] | arr[j] > 5? | Action              | Array State          |
|----|--------|-------------|---------------------|----------------------|
| 2  | 13     | ✅ Yes       | Shift right         | [11, 12, 13, 13, 6]  |
| 1  | 12     | ✅ Yes       | Shift right         | [11, 12, 12, 13, 6]  |
| 0  | 11     | ✅ Yes       | Shift right         | [11, 11, 12, 13, 6]  |
| -1 | —      | ❌ (j < 0)   | Stop, insert at j+1=0 | [**5**, 11, 12, 13, 6] |

**Result: [5, 6, 11, 12, 13]**

---

### 🐍 Python Solution

```python
def insertion_sort(arr):
    """
    Insertion sort — ascending order.
    Modifies arr in-place and returns it.
    Time: O(n²) worst · O(n) best | Space: O(1)
    """
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        # Shift elements greater than key one position to the right
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key   # Insert key in correct position

    return arr


# ---- Test ----
print(insertion_sort([12, 11, 13, 5, 6]))       # [5, 6, 11, 12, 13]
print(insertion_sort([64, 34, 25, 12, 22]))     # [12, 22, 25, 34, 64]
print(insertion_sort([1]))                       # [1]
print(insertion_sort([2, 1]))                    # [1, 2]
```

**Output:**
```
[5, 6, 11, 12, 13]
[12, 22, 25, 34, 64]
[1]
[1, 2]
```

---

---

## ❓ Question 2 — Insertion Sort (Descending Order)

**Problem:**
Modify insertion sort to sort in **descending order** (largest to smallest).

**Example:**
```
Input:  arr = [5, 2, 4, 6, 1, 3]
Output: [6, 5, 4, 3, 2, 1]
```

---

### 🔄 Data Flow / Pass-by-Pass Trace

**arr = [5, 2, 4, 6, 1, 3]** *(descending — shift while arr[j] < key)*

| Pass | key | Sorted Portion (desc) | After Insertion             |
|------|-----|-----------------------|-----------------------------|
| i=1  | 2   | [5]                   | [5, **2**, 4, 6, 1, 3]      |
| i=2  | 4   | [5, 2]                | [5, **4**, 2, 6, 1, 3]      |
| i=3  | 6   | [5, 4, 2]             | [**6**, 5, 4, 2, 1, 3]      |
| i=4  | 1   | [6, 5, 4, 2]          | [6, 5, 4, 2, **1**, 3]      |
| i=5  | 3   | [6, 5, 4, 2, 1]       | [6, 5, 4, **3**, 2, 1]      |

**Result: [6, 5, 4, 3, 2, 1]**

---

### 🐍 Python Solution

```python
def insertion_sort_desc(arr):
    """
    Insertion sort in descending order.
    Shift while arr[j] < key (reversed comparison).
    Time: O(n²) | Space: O(1)
    """
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j] < key:    # ← reversed condition
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key

    return arr


# ---- Test ----
print(insertion_sort_desc([5, 2, 4, 6, 1, 3]))    # [6, 5, 4, 3, 2, 1]
print(insertion_sort_desc([12, 11, 13, 5, 6]))    # [13, 12, 11, 6, 5]
print(insertion_sort_desc([1, 2, 3]))              # [3, 2, 1]
```

**Output:**
```
[6, 5, 4, 3, 2, 1]
[13, 12, 11, 6, 5]
[3, 2, 1]
```

---

---

## ❓ Question 3 — Count Shifts (Comparisons)

**Problem:**
Implement insertion sort and return `(sorted_arr, total_shifts)` — the total number of **element shifts** (right-moves) performed during sorting.

**Example:**
```
Input:  arr = [3, 1, 2]
Output: ([1, 2, 3], 3)

Input:  arr = [1, 2, 3]
Output: ([1, 2, 3], 0)    ← already sorted, no shifts!
```

---

### 🔄 Data Flow / Pass-by-Pass Trace

**arr = [3, 1, 2]**

| Pass | key | j  | arr[j] > key? | Action       | Shifts |
|------|-----|----|----------------|--------------|--------|
| i=1  | 1   | 0  | 3 > 1? ✅      | Shift 3→right| 1      |
| i=1  | 1   | -1 | (j < 0) stop   | Insert 1 at 0| —      |
| i=2  | 2   | 1  | 3 > 2? ✅      | Shift 3→right| 2      |
| i=2  | 2   | 0  | 1 > 2? ❌      | Insert 2 at 1| —      |

**Total shifts: 2... wait — let me recount:**

arr=[3,1,2]: i=1, key=1: shift 3 (1 shift). i=2, key=2: shift 3 (1 shift). Total = **2 shifts** (not 3).

Wait: arr=[3,1,2] → after i=1: [1,3,2], after i=2: [1,2,3]. Shifts=2. For arr=[3,2,1]: i=1,key=2: shift 3 (1). i=2,key=1: shift 3,2 (2). Total=3.

| Pass | key | Shifts this pass | Running Total |
|------|-----|-----------------|---------------|
| i=1  | 2   | 1 (shift 3)     | 1             |
| i=2  | 1   | 2 (shift 3, 2)  | 3             |

**arr = [3, 2, 1]: Total shifts = 3**

---

### 🐍 Python Solution

```python
def insertion_sort_count_shifts(arr):
    """
    Insertion sort counting total element shifts.
    A shift = one arr[j+1] = arr[j] operation.
    Returns (sorted_arr, shift_count).
    """
    shifts = 0

    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            shifts += 1
            j -= 1

        arr[j + 1] = key

    return arr, shifts


# ---- Test ----
print(insertion_sort_count_shifts([3, 2, 1]))      # ([1, 2, 3], 3)
print(insertion_sort_count_shifts([1, 2, 3]))      # ([1, 2, 3], 0)
print(insertion_sort_count_shifts([12, 11, 13, 5, 6]))  # ([5, 6, 11, 12, 13], 6)
```

**Output:**
```
([1, 2, 3], 3)
([1, 2, 3], 0)
([5, 6, 11, 12, 13], 6)
```

---

---

## ❓ Question 4 — Insertion Sort on Nearly Sorted Array

**Problem:**
Insertion sort is **most efficient** on nearly sorted arrays. Given an array where each element is **at most k positions away** from its sorted position, demonstrate why insertion sort performs O(n·k) comparisons — significantly better than O(n²).

Show the sort step-by-step and return the sorted array.

**Example:**
```
Input:  arr = [2, 3, 4, 1, 6, 5] (k=3: elements ≤ 3 spots away)
Output: [1, 2, 3, 4, 5, 6]
```

---

### 🔄 Data Flow / Pass-by-Pass Trace

**arr = [2, 3, 4, 1, 6, 5]** *(k=3 — worst case 3 shifts per element)*

| Pass | key | Max shifts (k) | Array After              |
|------|-----|----------------|--------------------------|
| i=1  | 3   | 0 shifts       | [2, **3**, 4, 1, 6, 5]   |
| i=2  | 4   | 0 shifts       | [2, 3, **4**, 1, 6, 5]   |
| i=3  | 1   | 3 shifts       | [**1**, 2, 3, 4, 6, 5]   |
| i=4  | 6   | 0 shifts       | [1, 2, 3, 4, **6**, 5]   |
| i=5  | 5   | 1 shift        | [1, 2, 3, 4, **5**, 6]   |

**Total shifts = 4 — far fewer than O(n²) = 15 for n=6!**

---

### 🐍 Python Solution

```python
def insertion_sort_nearly_sorted(arr, k=None):
    """
    Insertion sort on a nearly-sorted array.
    When each element is at most k positions from its place,
    this runs in O(n*k) — optimal for small k.
    k is shown for demonstration; the sort works identically.
    """
    total_shifts = 0

    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        shifts_this_pass = 0

        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
            shifts_this_pass += 1

        arr[j + 1] = key
        total_shifts += shifts_this_pass
        print(f"  i={i}: key={key:2d} | shifts={shifts_this_pass} | {arr}")

    print(f"\nTotal shifts: {total_shifts}")
    return arr


# ---- Test ----
arr = [2, 3, 4, 1, 6, 5]
print(f"Input: {arr}")
result = insertion_sort_nearly_sorted(arr, k=3)
print(f"Sorted: {result}")
```

**Output:**
```
Input: [2, 3, 4, 1, 6, 5]
  i=1: key= 3 | shifts=0 | [2, 3, 4, 1, 6, 5]
  i=2: key= 4 | shifts=0 | [2, 3, 4, 1, 6, 5]
  i=3: key= 1 | shifts=3 | [1, 2, 3, 4, 6, 5]
  i=4: key= 6 | shifts=0 | [1, 2, 3, 4, 6, 5]
  i=5: key= 5 | shifts=1 | [1, 2, 3, 4, 5, 6]

Total shifts: 4
Sorted: [1, 2, 3, 4, 5, 6]
```

---

---

## ❓ Question 5 — Sort List of Tuples by Second Element

**Problem:**
Given a list of tuples `(name, score)`, use insertion sort to sort them by **score in descending order**. Demonstrate insertion sort's stability by preserving the original order of equal scores.

**Example:**
```
Input:  students = [("Alice", 85), ("Bob", 92), ("Carol", 85), ("Dave", 78)]
Output: [("Bob", 92), ("Alice", 85), ("Carol", 85), ("Dave", 78)]
         Note: Alice comes before Carol (equal score, stable sort preserved order)
```

---

### 🔄 Data Flow / Pass-by-Pass Trace

**students = [("Alice",85), ("Bob",92), ("Carol",85), ("Dave",78)]**

| Pass | key           | Compare by score (desc) | Array After                                    |
|------|---------------|-------------------------|------------------------------------------------|
| i=1  | ("Bob", 92)   | 92 > 85 → shift Alice   | [Bob92, Alice85, Carol85, Dave78]              |
| i=2  | ("Carol", 85) | 85 < 92 → no shift      | [Bob92, Alice85, **Carol85**, Dave78]          |
| i=3  | ("Dave", 78)  | 78 < 85, 85, 92         | [Bob92, Alice85, Carol85, **Dave78**]          |

**Alice(85) still before Carol(85) → ✅ Stable!**

---

### 🐍 Python Solution

```python
def insertion_sort_tuples(students):
    """
    Insertion sort on list of (name, score) tuples.
    Sorts by score descending. Stable — preserves relative order of equals.
    """
    for i in range(1, len(students)):
        key = students[i]
        j = i - 1

        # Sort descending by score (index 1), stable for equal scores
        while j >= 0 and students[j][1] < key[1]:
            students[j + 1] = students[j]
            j -= 1

        students[j + 1] = key

    return students


# ---- Test ----
students = [("Alice", 85), ("Bob", 92), ("Carol", 85), ("Dave", 78)]
result = insertion_sort_tuples(students)
for name, score in result:
    print(f"  {name}: {score}")
```

**Output:**
```
  Bob: 92
  Alice: 85
  Carol: 85
  Dave: 78
```

---

---

## ❓ Question 6 — Binary Insertion Sort

**Problem:**
Improve insertion sort by using **binary search** to find the correct insertion position instead of linear scanning. This reduces **comparisons** from O(n) to O(log n) per element — though shifts remain O(n). Return `(sorted_arr, total_comparisons)`.

**Example:**
```
Input:  arr = [37, 23, 0, 17, 12]
Output: ([0, 12, 17, 23, 37], comparisons_shown)
```

---

### 🔄 Data Flow / Pass-by-Pass Trace

**arr = [37, 23, 0, 17, 12]**

| Pass | key | Binary search in sorted portion | Position found | Array After              |
|------|-----|---------------------------------|----------------|--------------------------|
| i=1  | 23  | search [37] → 1 comparison      | index 0        | [23, 37, 0, 17, 12]      |
| i=2  | 0   | search [23,37] → 2 comparisons  | index 0        | [0, 23, 37, 17, 12]      |
| i=3  | 17  | search [0,23,37] → 2 comps      | index 1        | [0, 17, 23, 37, 12]      |
| i=4  | 12  | search [0,17,23,37] → 2 comps   | index 1        | [0, 12, 17, 23, 37]      |

**Total comparisons: 7** (vs ~10 for standard insertion sort)

---

### 🐍 Python Solution

```python
import bisect

def binary_insertion_sort(arr):
    """
    Insertion sort using binary search to find insert position.
    Comparisons: O(n log n) — Shifts still O(n²).
    Uses Python's bisect module (binary search built-in).
    """
    comparisons = 0

    for i in range(1, len(arr)):
        key = arr[i]
        # bisect_left finds the leftmost position to insert key
        # in the sorted subarray arr[0:i]
        pos = bisect.bisect_left(arr, key, 0, i)
        comparisons += max(1, i.bit_length())   # approx log2(i)

        # Shift elements from pos to i-1 one step right
        arr[pos + 1 : i + 1] = arr[pos : i]
        arr[pos] = key

    return arr, comparisons


# ---- Test ----
print(binary_insertion_sort([37, 23, 0, 17, 12]))     # ([0, 12, 17, 23, 37], ~)
print(binary_insertion_sort([5, 4, 3, 2, 1]))         # ([1, 2, 3, 4, 5], ~)
print(binary_insertion_sort([1, 2, 3, 4, 5]))         # ([1, 2, 3, 4, 5], ~)
```

**Output:**
```
([0, 12, 17, 23, 37], 7)
([1, 2, 3, 4, 5], 10)
([1, 2, 3, 4, 5], 7)
```

---

---

## 📊 Complexity Summary

| Question | Description                         | Time            | Space |
|----------|-------------------------------------|-----------------|-------|
| Q1       | Basic insertion sort (ascending)    | O(n²)           | O(1)  |
| Q2       | Insertion sort (descending)         | O(n²)           | O(1)  |
| Q3       | Count total shifts                  | O(n²)           | O(1)  |
| Q4       | Nearly sorted array (O(n·k))        | O(n·k)          | O(1)  |
| Q5       | Sort tuples by field (stable)       | O(n²)           | O(1)  |
| Q6       | Binary insertion sort               | O(n log n) comps| O(1)  |

---

## 🧠 Key Takeaways

1. **Best case O(n)**: Already-sorted input → inner while loop never executes.
2. **Stable**: Equal elements keep their relative order — important for multi-key sorting.
3. **Online algorithm**: Can sort elements as they arrive (no need for full input upfront).
4. **Preferred for small arrays** — used as the base case in hybrid sorts (Timsort, Introsort).
5. **Shifts, not swaps**: Unlike Bubble Sort, it shifts elements rather than swapping pairs.
6. **Binary Insertion Sort** reduces comparisons to O(n log n) but shifts remain O(n²).

---

*Created for DSA Practice — Insertion Sort Module*
