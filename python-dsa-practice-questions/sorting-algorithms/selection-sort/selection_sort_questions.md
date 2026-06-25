# 🎯 Selection Sort — Practice Questions

> **Algorithm Type:** Sorting (Comparison-based)
> **Time Complexity:** O(n²) — always, regardless of input
> **Space Complexity:** O(1) — In-place
> **Stable:** ❌ No (standard) · ✅ Yes (with linked list)

---

## 📘 What is Selection Sort?

Selection Sort divides the array into a **sorted** and **unsorted** portion. It repeatedly finds the **minimum element** from the unsorted portion and **swaps it** to the front of the unsorted portion, growing the sorted region one element at a time.

### Core Algorithm

```
ALGORITHM SelectionSort(arr):
    n ← len(arr)
    FOR i FROM 0 TO n-2:               ← position to fill
        min_idx ← i                    ← assume current is minimum
        FOR j FROM i+1 TO n-1:
            IF arr[j] < arr[min_idx]:
                min_idx ← j            ← found a smaller element
        IF min_idx != i:
            SWAP arr[i], arr[min_idx]  ← place min at position i
```

### Key Characteristics

| Property          | Value                     |
|-------------------|---------------------------|
| Best Case         | O(n²) — always scans all  |
| Worst Case        | O(n²)                     |
| Average Case      | O(n²)                     |
| Space Complexity  | O(1)                      |
| Stable            | ❌ No (standard)          |
| Adaptive          | ❌ No                     |
| In-place          | ✅ Yes                    |
| Swaps             | O(n) — minimal swaps!     |

---

---

## ❓ Question 1 — Basic Selection Sort (Ascending)

**Problem:**
Given an unsorted list of integers, implement selection sort to arrange them in **ascending order**.

**Example:**
```
Input:  arr = [64, 25, 12, 22, 11]
Output: [11, 12, 22, 25, 64]
```

---

### 🔄 Data Flow / Pass-by-Pass Trace

**arr = [64, 25, 12, 22, 11]**

| Pass (i) | Unsorted Portion         | Min Found   | Swap          | Array After                    |
|----------|--------------------------|-------------|---------------|--------------------------------|
| i=0      | [64, 25, 12, 22, **11**] | 11 (idx 4)  | swap 64 ↔ 11  | [**11**, 25, 12, 22, 64]       |
| i=1      | [25, **12**, 22, 64]     | 12 (idx 2)  | swap 25 ↔ 12  | [11, **12**, 25, 22, 64]       |
| i=2      | [25, **22**, 64]         | 22 (idx 3)  | swap 25 ↔ 22  | [11, 12, **22**, 25, 64]       |
| i=3      | [**25**, 64]             | 25 (idx 3)  | no swap       | [11, 12, 22, **25**, 64]       |

**Result: [11, 12, 22, 25, 64]** — only **3 swaps** for 5 elements!

---

### 🐍 Python Solution

```python
def selection_sort(arr):
    """
    Basic selection sort — ascending order.
    Finds minimum in unsorted portion and swaps to front.
    Time: O(n²) always | Space: O(1) | Swaps: O(n)
    """
    n = len(arr)

    for i in range(n - 1):
        min_idx = i  # Assume current position holds the minimum

        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j  # Found a smaller element

        if min_idx != i:
            arr[i], arr[min_idx] = arr[min_idx], arr[i]  # Swap

    return arr


# ---- Test ----
print(selection_sort([64, 25, 12, 22, 11]))   # [11, 12, 22, 25, 64]
print(selection_sort([29, 10, 14, 37, 13]))   # [10, 13, 14, 29, 37]
print(selection_sort([1]))                     # [1]
print(selection_sort([5, 4, 3, 2, 1]))        # [1, 2, 3, 4, 5]
```

**Output:**
```
[11, 12, 22, 25, 64]
[10, 13, 14, 29, 37]
[1]
[1, 2, 3, 4, 5]
```

---

---

## ❓ Question 2 — Selection Sort (Descending Order)

**Problem:**
Modify selection sort to sort in **descending order** by finding the **maximum** element each pass instead of the minimum.

**Example:**
```
Input:  arr = [29, 10, 14, 37, 13]
Output: [37, 29, 14, 13, 10]
```

---

### 🔄 Data Flow / Pass-by-Pass Trace

**arr = [29, 10, 14, 37, 13]**

| Pass (i) | Unsorted Portion         | Max Found   | Swap          | Array After                  |
|----------|--------------------------|-------------|---------------|------------------------------|
| i=0      | [29, 10, 14, **37**, 13] | 37 (idx 3)  | swap 29 ↔ 37  | [**37**, 10, 14, 29, 13]     |
| i=1      | [10, 14, **29**, 13]     | 29 (idx 3)  | swap 10 ↔ 29  | [37, **29**, 14, 10, 13]     |
| i=2      | [**14**, 10, 13]         | 14 (idx 2)  | no swap       | [37, 29, **14**, 10, 13]     |
| i=3      | [10, **13**]             | 13 (idx 4)  | swap 10 ↔ 13  | [37, 29, 14, **13**, 10]     |

**Result: [37, 29, 14, 13, 10]**

---

### 🐍 Python Solution

```python
def selection_sort_desc(arr):
    """
    Selection sort in descending order.
    Finds MAXIMUM in unsorted portion each pass.
    Time: O(n²) | Space: O(1)
    """
    n = len(arr)

    for i in range(n - 1):
        max_idx = i  # Assume current holds the maximum

        for j in range(i + 1, n):
            if arr[j] > arr[max_idx]:
                max_idx = j  # Found a larger element

        if max_idx != i:
            arr[i], arr[max_idx] = arr[max_idx], arr[i]

    return arr


# ---- Test ----
print(selection_sort_desc([29, 10, 14, 37, 13]))  # [37, 29, 14, 13, 10]
print(selection_sort_desc([64, 25, 12, 22, 11]))  # [64, 25, 22, 12, 11]
print(selection_sort_desc([1, 2, 3, 4, 5]))       # [5, 4, 3, 2, 1]
```

**Output:**
```
[37, 29, 14, 13, 10]
[64, 25, 22, 12, 11]
[5, 4, 3, 2, 1]
```

---

---

## ❓ Question 3 — Count Swaps and Comparisons

**Problem:**
Implement selection sort and return `(sorted_arr, swaps, comparisons)`. Selection sort is famous for making **very few swaps** — at most n-1 — making it good when swap cost is high.

**Example:**
```
Input:  arr = [5, 3, 1, 4, 2]
Output: ([1, 2, 3, 4, 5], swaps=4, comparisons=10)
```

---

### 🔄 Data Flow / Pass-by-Pass Trace

**arr = [5, 3, 1, 4, 2]** *(n=5)*

| Pass | Comparisons Made | Min Found At | Swap? | Swap Count |
|------|------------------|--------------|-------|------------|
| i=0  | 4 (j=1,2,3,4)   | idx 2 (val 1)| Yes   | 1          |
| i=1  | 3 (j=2,3,4)     | idx 4 (val 2)| Yes   | 2          |
| i=2  | 2 (j=3,4)       | idx 3 (val 3)| Yes   | 3          |
| i=3  | 1 (j=4)         | idx 3 (val 4)| No    | 3          |

**Total comparisons = 4+3+2+1 = 10 = n(n-1)/2**
**Total swaps = 3 (at most n-1)**

---

### 🐍 Python Solution

```python
def selection_sort_count(arr):
    """
    Selection sort tracking swaps and comparisons.
    Demonstrates O(n²) comparisons but only O(n) swaps.
    Returns (sorted_arr, swaps, comparisons).
    """
    n = len(arr)
    swaps = 0
    comparisons = 0

    for i in range(n - 1):
        min_idx = i

        for j in range(i + 1, n):
            comparisons += 1
            if arr[j] < arr[min_idx]:
                min_idx = j

        if min_idx != i:
            arr[i], arr[min_idx] = arr[min_idx], arr[i]
            swaps += 1

    return arr, swaps, comparisons


# ---- Test ----
arr1 = [5, 3, 1, 4, 2]
sorted_arr, s, c = selection_sort_count(arr1)
print(f"Sorted: {sorted_arr} | Swaps: {s} | Comparisons: {c}")

arr2 = [1, 2, 3, 4, 5]    # Already sorted
sorted_arr, s, c = selection_sort_count(arr2)
print(f"Sorted: {sorted_arr} | Swaps: {s} | Comparisons: {c}")
```

**Output:**
```
Sorted: [1, 2, 3, 4, 5] | Swaps: 3 | Comparisons: 10
Sorted: [1, 2, 3, 4, 5] | Swaps: 0 | Comparisons: 10
```

---

---

## ❓ Question 4 — Find K Largest Elements

**Problem:**
Using selection sort logic (finding the max each pass), extract the **k largest elements** in **descending order** without fully sorting the array. Return the k largest values.

**Example:**
```
Input:  arr = [7, 10, 4, 3, 20, 15], k = 3
Output: [20, 15, 10]   ← top 3 largest
```

---

### 🔄 Data Flow / Pass-by-Pass Trace

**arr = [7, 10, 4, 3, 20, 15], k = 3**

| Pass | Unsorted Portion              | Max Found | Array After                     | Result So Far |
|------|-------------------------------|-----------|---------------------------------|---------------|
| 1    | [7, 10, 4, 3, **20**, 15]    | 20 (idx4) | [**20**, 10, 4, 3, 7, 15]      | [20]          |
| 2    | [10, 4, 3, 7, **15**]        | 15 (idx5) | [20, **15**, 4, 3, 7, 10]      | [20, 15]      |
| 3    | [4, 3, 7, **10**]            | 10 (idx5) | [20, 15, **10**, 3, 7, 4]      | [20, 15, 10]  |

**Stop after k=3 passes → Result: [20, 15, 10]**

---

### 🐍 Python Solution

```python
def k_largest_selection(arr, k):
    """
    Find k largest elements using selection sort's max-finding logic.
    Runs only k passes — no need to sort the entire array.
    Returns top k values in descending order.
    Time: O(n*k) | Space: O(n) for copy
    """
    arr = arr[:]  # don't mutate original
    n = len(arr)
    result = []

    for i in range(k):
        max_idx = i

        for j in range(i + 1, n):
            if arr[j] > arr[max_idx]:
                max_idx = j

        arr[i], arr[max_idx] = arr[max_idx], arr[i]
        result.append(arr[i])

    return result


# ---- Test ----
arr = [7, 10, 4, 3, 20, 15]
print(k_largest_selection(arr, 3))   # [20, 15, 10]
print(k_largest_selection(arr, 1))   # [20]
print(k_largest_selection(arr, 6))   # [20, 15, 10, 7, 4, 3]
```

**Output:**
```
[20, 15, 10]
[20]
[20, 15, 10, 7, 4, 3]
```

---

---

## ❓ Question 5 — Stability Demonstration

**Problem:**
Demonstrate that **standard selection sort is NOT stable** by sorting a list of tuples `(name, score)` by score. Show that elements with equal scores may change relative order. Then implement a **stable version**.

**Example:**
```
Input:  students = [("Alice",85), ("Bob",72), ("Carol",85), ("Dave",60)]

Standard selection sort output may give: [Dave60, Bob72, Carol85, Alice85]
                                          ← Carol before Alice (unstable!)

Stable version should give:             [Dave60, Bob72, Alice85, Carol85]
                                          ← Alice before Carol (preserved!)
```

---

### 🔄 Data Flow / Pass-by-Pass Trace

**students = [("Alice",85), ("Bob",72), ("Carol",85), ("Dave",60)]**
*(sort ascending by score)*

**Standard (unstable):**

| Pass | Min Found        | Swap                         | Array After                                |
|------|-----------------|-------------------------------|--------------------------------------------|
| i=0  | Dave,60 (idx 3)  | swap Alice,85 ↔ Dave,60      | [Dave60, Bob72, Carol85, **Alice85**]      |
| i=1  | Bob,72 (idx 1)   | no swap needed                | [Dave60, Bob72, Carol85, Alice85]          |
| i=2  | Carol,85 (idx 2) | no swap needed                | [Dave60, Bob72, Carol85, Alice85]          |

Carol now comes before Alice — order reversed for equal scores! ❌

---

### 🐍 Python Solution

```python
def selection_sort_unstable(students):
    """Standard selection sort — NOT stable for equal keys."""
    arr = students[:]
    n = len(arr)
    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j][1] < arr[min_idx][1]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr


def selection_sort_stable(students):
    """
    Stable selection sort — instead of swapping, shift elements.
    Finds minimum, then SHIFTS (like insertion sort) to preserve relative order.
    """
    arr = students[:]
    n = len(arr)

    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j][1] < arr[min_idx][1]:
                min_idx = j

        # Shift min element left to position i (preserves relative order)
        min_val = arr[min_idx]
        while min_idx > i:
            arr[min_idx] = arr[min_idx - 1]
            min_idx -= 1
        arr[i] = min_val

    return arr


# ---- Test ----
students = [("Alice", 85), ("Bob", 72), ("Carol", 85), ("Dave", 60)]

print("Unstable:", [(n, s) for n, s in selection_sort_unstable(students)])
print("Stable:  ", [(n, s) for n, s in selection_sort_stable(students)])
```

**Output:**
```
Unstable: [('Dave', 60), ('Bob', 72), ('Carol', 85), ('Alice', 85)]
Stable:   [('Dave', 60), ('Bob', 72), ('Alice', 85), ('Carol', 85)]
```

---

---

## ❓ Question 6 — Double-Ended Selection Sort

**Problem:**
Optimize selection sort by finding **both the minimum AND maximum** in each pass, placing the min at the front and max at the end simultaneously. This halves the number of passes needed.

**Example:**
```
Input:  arr = [3, 1, 4, 1, 5, 9, 2, 6]
Output: [1, 1, 2, 3, 4, 5, 6, 9]
(completes in ~n/2 passes instead of n-1)
```

---

### 🔄 Data Flow / Pass-by-Pass Trace

**arr = [3, 1, 4, 1, 5, 9, 2, 6]** *(n=8, only 4 passes needed)*

| Pass | Range    | Min     | Max      | Array After                       |
|------|----------|---------|----------|-----------------------------------|
| 1    | [0..7]   | 1(idx1) | 9(idx5)  | [**1**, 4, 1, 5, 3, 2, 6, **9**] |
| 2    | [1..6]   | 1(idx2) | 6(idx6)  | [1, **1**, 5, 3, 2, 4, **6**, 9] |
| 3    | [2..5]   | 2(idx4) | 5(idx2)  | [1, 1, **2**, 3, 4, **5**, 6, 9] |
| 4    | [3..4]   | 3(idx3) | 4(idx4)  | [1, 1, 2, **3**, **4**, 5, 6, 9] |

**4 passes (n/2) instead of 7 (n-1)!**

---

### 🐍 Python Solution

```python
def double_ended_selection_sort(arr):
    """
    Optimized selection sort: finds min AND max in each pass.
    Reduces passes from n-1 to roughly n/2.
    Time: O(n²) but ~2x fewer passes | Space: O(1)
    """
    left  = 0
    right = len(arr) - 1

    while left < right:
        min_idx = left
        max_idx = left

        for k in range(left, right + 1):
            if arr[k] < arr[min_idx]:
                min_idx = k
            if arr[k] > arr[max_idx]:
                max_idx = k

        # Place minimum at left boundary
        arr[left], arr[min_idx] = arr[min_idx], arr[left]

        # If the max was at 'left', it got swapped to min_idx — update
        if max_idx == left:
            max_idx = min_idx

        # Place maximum at right boundary
        arr[right], arr[max_idx] = arr[max_idx], arr[right]

        left  += 1
        right -= 1

    return arr


# ---- Test ----
print(double_ended_selection_sort([3, 1, 4, 1, 5, 9, 2, 6]))
# Output: [1, 1, 2, 3, 4, 5, 6, 9]

print(double_ended_selection_sort([64, 25, 12, 22, 11]))
# Output: [11, 12, 22, 25, 64]

print(double_ended_selection_sort([5, 4, 3, 2, 1]))
# Output: [1, 2, 3, 4, 5]
```

**Output:**
```
[1, 1, 2, 3, 4, 5, 6, 9]
[11, 12, 22, 25, 64]
[1, 2, 3, 4, 5]
```

---

---

## 📊 Complexity Summary

| Question | Description                        | Time   | Swaps | Space |
|----------|------------------------------------|--------|-------|-------|
| Q1       | Basic selection sort (ascending)   | O(n²)  | O(n)  | O(1)  |
| Q2       | Selection sort (descending)        | O(n²)  | O(n)  | O(1)  |
| Q3       | Count swaps & comparisons          | O(n²)  | O(n)  | O(1)  |
| Q4       | Find k largest elements            | O(n·k) | O(k)  | O(n)* |
| Q5       | Stability fix                      | O(n²)  | O(n²)**| O(1) |
| Q6       | Double-ended selection sort        | O(n²)  | O(n)  | O(1)  |

> *O(n) for array copy
> **Stable version uses shifts — O(n²) total moves

---

## ⚡ Sorting Algorithm Comparison

| Algorithm      | Best    | Average | Worst  | Space | Stable | Swaps  |
|----------------|---------|---------|--------|-------|--------|--------|
| Bubble Sort    | O(n)    | O(n²)   | O(n²)  | O(1)  | ✅ Yes | O(n²)  |
| Insertion Sort | O(n)    | O(n²)   | O(n²)  | O(1)  | ✅ Yes | O(n²)  |
| Selection Sort | O(n²)   | O(n²)   | O(n²)  | O(1)  | ❌ No  | O(n)   |

---

## 🧠 Key Takeaways

1. **Always O(n²)** — selection sort scans the full unsorted portion every pass, even if sorted.
2. **Minimum swaps** — makes at most n-1 swaps, ideal when write operations are expensive (e.g., flash memory).
3. **Unstable** — swapping can move equal elements out of their original order.
4. **Double-ended optimization** halves passes but doesn't change overall time complexity.
5. **Not adaptive** — takes the same time regardless of whether the input is sorted or not.
6. **Best use case**: When minimizing writes/swaps matters more than minimizing comparisons.

---

*Created for DSA Practice — Selection Sort Module*
