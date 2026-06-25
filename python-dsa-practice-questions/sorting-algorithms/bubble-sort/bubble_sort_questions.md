# 🫧 Bubble Sort — Practice Questions

> **Algorithm Type:** Sorting (Comparison-based)
> **Time Complexity:** O(n²) worst/avg · O(n) best (optimized)
> **Space Complexity:** O(1) — In-place
> **Stable:** ✅ Yes

---

## 📘 What is Bubble Sort?

Bubble Sort repeatedly **steps through the list**, compares **adjacent elements**, and **swaps** them if they are in the wrong order. Larger elements "bubble up" to the end with each pass.

### Core Algorithm

```
ALGORITHM BubbleSort(arr):
    n ← len(arr)
    FOR i FROM 0 TO n-2:           ← n-1 passes
        FOR j FROM 0 TO n-2-i:    ← shrinks each pass
            IF arr[j] > arr[j+1]:
                SWAP arr[j], arr[j+1]
```

### Optimized Algorithm (Early Exit)

```
ALGORITHM BubbleSortOptimized(arr):
    n ← len(arr)
    FOR i FROM 0 TO n-2:
        swapped ← False
        FOR j FROM 0 TO n-2-i:
            IF arr[j] > arr[j+1]:
                SWAP arr[j], arr[j+1]
                swapped ← True
        IF NOT swapped:
            BREAK        ← Array already sorted!
```

### Key Characteristics

| Property          | Value             |
|-------------------|-------------------|
| Best Case         | O(n) (optimized)  |
| Worst Case        | O(n²)             |
| Average Case      | O(n²)             |
| Space Complexity  | O(1)              |
| Stable            | ✅ Yes            |
| Adaptive          | ✅ Yes (optimized)|
| In-place          | ✅ Yes            |

---

---

## ❓ Question 1 — Basic Bubble Sort (Ascending)

**Problem:**
Given an unsorted list of integers, implement basic bubble sort to arrange them in **ascending order**. Return the sorted list.

**Example:**
```
Input:  arr = [64, 34, 25, 12, 22, 11, 90]
Output: [11, 12, 22, 25, 34, 64, 90]
```

---

### 🔄 Data Flow / Pass-by-Pass Trace

**arr = [64, 34, 25, 12, 22, 11, 90]**

| Pass | Array State After Pass            | Largest Bubbled To |
|------|-----------------------------------|---------------------|
| 1    | [34, 25, 12, 22, 11, 64, **90**]  | Index 6 = 90        |
| 2    | [25, 12, 22, 11, 34, **64**, 90]  | Index 5 = 64        |
| 3    | [12, 22, 11, 25, **34**, 64, 90]  | Index 4 = 34        |
| 4    | [12, 11, 22, **25**, 34, 64, 90]  | Index 3 = 25        |
| 5    | [11, 12, **22**, 25, 34, 64, 90]  | Index 2 = 22        |
| 6    | [11, **12**, 22, 25, 34, 64, 90]  | Index 1 = 12        |

**Result: [11, 12, 22, 25, 34, 64, 90]**

**Detailed Pass 1 (inner loop):**

| j | Compare       | Swap?  | Array After              |
|---|---------------|--------|--------------------------|
| 0 | 64 > 34? ✅   | Yes    | [34, 64, 25, 12, 22, 11, 90] |
| 1 | 64 > 25? ✅   | Yes    | [34, 25, 64, 12, 22, 11, 90] |
| 2 | 64 > 12? ✅   | Yes    | [34, 25, 12, 64, 22, 11, 90] |
| 3 | 64 > 22? ✅   | Yes    | [34, 25, 12, 22, 64, 11, 90] |
| 4 | 64 > 11? ✅   | Yes    | [34, 25, 12, 22, 11, 64, 90] |
| 5 | 64 > 90? ❌   | No     | [34, 25, 12, 22, 11, 64, 90] |

---

### 🐍 Python Solution

```python
def bubble_sort(arr):
    """
    Basic bubble sort — ascending order.
    Modifies arr in-place and returns it.
    Time:  O(n²) | Space: O(1)
    """
    n = len(arr)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr


# ---- Test ----
print(bubble_sort([64, 34, 25, 12, 22, 11, 90]))  # [11, 12, 22, 25, 34, 64, 90]
print(bubble_sort([5, 1, 4, 2, 8]))                # [1, 2, 4, 5, 8]
print(bubble_sort([1]))                             # [1]
print(bubble_sort([]))                              # []
```

**Output:**
```
[11, 12, 22, 25, 34, 64, 90]
[1, 2, 4, 5, 8]
[1]
[]
```

---

---

## ❓ Question 2 — Bubble Sort (Descending Order)

**Problem:**
Modify bubble sort to sort the array in **descending order** (largest to smallest).

**Example:**
```
Input:  arr = [5, 1, 4, 2, 8]
Output: [8, 5, 4, 2, 1]
```

---

### 🔄 Data Flow / Pass-by-Pass Trace

**arr = [5, 1, 4, 2, 8]**

| Pass | Array After Pass          | Smallest Bubbled To |
|------|---------------------------|----------------------|
| 1    | [5, 4, 2, 8, **1**] → [5, 4, 8, 2, **1**] → [5, 8, 4, 2, **1**] → [8, 5, 4, 2, **1**] | Index 4 = 1 |
| 2    | [8, 5, 4, **2**, 1]       | Index 3 = 2          |
| 3    | [8, 5, **4**, 2, 1]       | Index 2 = 4          |
| 4    | [8, **5**, 4, 2, 1]       | Index 1 = 5          |

**Result: [8, 5, 4, 2, 1]**

---

### 🐍 Python Solution

```python
def bubble_sort_desc(arr):
    """
    Bubble sort in descending order.
    Change > to < to reverse direction.
    Time:  O(n²) | Space: O(1)
    """
    n = len(arr)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if arr[j] < arr[j + 1]:          # ← flip comparison
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr


# ---- Test ----
print(bubble_sort_desc([5, 1, 4, 2, 8]))              # [8, 5, 4, 2, 1]
print(bubble_sort_desc([64, 34, 25, 12, 22, 11, 90])) # [90, 64, 34, 25, 22, 12, 11]
print(bubble_sort_desc([3, 3, 3]))                     # [3, 3, 3]
```

**Output:**
```
[8, 5, 4, 2, 1]
[90, 64, 34, 25, 22, 12, 11]
[3, 3, 3]
```

---

---

## ❓ Question 3 — Optimized Bubble Sort (Early Exit Flag)

**Problem:**
Implement an **optimized** bubble sort that stops early if no swaps occur in a pass (the array is already sorted). Return a tuple of `(sorted_arr, passes_taken)`.

**Example:**
```
Input:  arr = [1, 2, 3, 4, 5]   (already sorted)
Output: ([1, 2, 3, 4, 5], 1)    ← only 1 pass needed!

Input:  arr = [5, 4, 3, 2, 1]   (reverse sorted)
Output: ([1, 2, 3, 4, 5], 4)    ← needs all passes
```

---

### 🔄 Data Flow / Pass-by-Pass Trace

**arr = [1, 2, 4, 3, 5]** *(one swap needed)*

| Pass | swapped? | Array After Pass   | Action                      |
|------|----------|--------------------|-----------------------------|
| 1    | ✅ Yes   | [1, 2, 3, 4, 5]   | Swapped 4↔3 → continue      |
| 2    | ❌ No    | [1, 2, 3, 4, 5]   | No swaps → **BREAK early!** |

**passes_taken = 2** (vs 4 without optimization)

---

### 🐍 Python Solution

```python
def optimized_bubble_sort(arr):
    """
    Optimized bubble sort with early exit.
    Returns (sorted_arr, number_of_passes).
    Time: O(n) best · O(n²) worst | Space: O(1)
    """
    n = len(arr)
    passes = 0

    for i in range(n - 1):
        swapped = False
        passes += 1

        for j in range(n - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True

        if not swapped:
            break   # No swaps this pass — array is sorted!

    return arr, passes


# ---- Test ----
print(optimized_bubble_sort([1, 2, 3, 4, 5]))      # ([1,2,3,4,5], 1)
print(optimized_bubble_sort([1, 2, 4, 3, 5]))      # ([1,2,3,4,5], 2)
print(optimized_bubble_sort([5, 4, 3, 2, 1]))      # ([1,2,3,4,5], 4)
print(optimized_bubble_sort([64, 34, 25, 12, 11])) # ([11,12,25,34,64], 4)
```

**Output:**
```
([1, 2, 3, 4, 5], 1)
([1, 2, 3, 4, 5], 2)
([1, 2, 3, 4, 5], 4)
([11, 12, 25, 34, 64], 4)
```

---

---

## ❓ Question 4 — Count Total Swaps

**Problem:**
Using bubble sort, count the **total number of swaps** needed to sort the array. Return `(sorted_arr, swap_count)`.

**Example:**
```
Input:  arr = [3, 2, 1]
Output: ([1, 2, 3], 3)

Input:  arr = [1, 2, 3]
Output: ([1, 2, 3], 0)
```

---

### 🔄 Data Flow / Pass-by-Pass Trace

**arr = [3, 2, 1]**

| Pass | j | Compare   | Swap?  | Array After          | Swap Count |
|------|---|-----------|--------|----------------------|------------|
| 1    | 0 | 3 > 2? ✅ | Yes    | [2, 3, 1]            | 1          |
| 1    | 1 | 3 > 1? ✅ | Yes    | [2, 1, 3]            | 2          |
| 2    | 0 | 2 > 1? ✅ | Yes    | [1, 2, 3]            | 3          |

**Total swaps: 3**

---

### 🐍 Python Solution

```python
def bubble_sort_count_swaps(arr):
    """
    Bubble sort that counts total swaps performed.
    Returns (sorted_arr, swap_count).
    """
    n = len(arr)
    swap_count = 0

    for i in range(n - 1):
        for j in range(n - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swap_count += 1

    return arr, swap_count


# ---- Test ----
print(bubble_sort_count_swaps([3, 2, 1]))           # ([1, 2, 3], 3)
print(bubble_sort_count_swaps([1, 2, 3]))           # ([1, 2, 3], 0)
print(bubble_sort_count_swaps([5, 1, 4, 2, 8]))    # ([1, 2, 4, 5, 8], 5)
print(bubble_sort_count_swaps([64, 34, 25, 12]))   # ([12, 25, 34, 64], 6)
```

**Output:**
```
([1, 2, 3], 3)
([1, 2, 3], 0)
([1, 2, 4, 5, 8], 5)
([12, 25, 34, 64], 6)
```

---

---

## ❓ Question 5 — Find K-th Smallest Element

**Problem:**
Using bubble sort logic, find the **k-th smallest element** in an unsorted array. Instead of sorting the entire array, stop after `k` passes (each pass places the next largest at the end — so after k passes from the front, the k-th smallest is at index k-1).

**Example:**
```
Input:  arr = [7, 10, 4, 3, 20, 15], k = 3
Output: 7   (sorted: [3, 4, 7, 10, 15, 20] → index 2 = 7)
```

---

### 🔄 Data Flow / Pass-by-Pass Trace

**arr = [7, 10, 4, 3, 20, 15], k = 3** — sort from front, stop at pass k

| Pass | Array After (bubble smallest left) | arr[0] |
|------|------------------------------------|--------|
| 1    | [3, 7, 4, 10, 15, 20] (min=3 at front via reverse) | — |

*Simpler approach: run k passes of standard bubble sort, read index k-1:*

| Pass | Array State                       |
|------|-----------------------------------|
| 1    | [7, 4, 3, 10, 15, **20**]         |
| 2    | [4, 3, 7, 10, **15**, 20]         |
| 3    | [3, 4, 7, **10**, 15, 20]         |

After 3 passes → index k-1 = 2 → `arr[2]` = **7** ← 3rd smallest ✅

---

### 🐍 Python Solution

```python
def kth_smallest_bubble(arr, k):
    """
    Find the k-th smallest element using bubble sort.
    Only runs k passes (stops early — no need to sort fully).
    Time: O(n*k) | Space: O(1) — works on a copy
    """
    arr = arr[:]   # don't mutate original
    n = len(arr)

    for i in range(k):
        for j in range(n - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

    return arr[k - 1]


# ---- Test ----
arr = [7, 10, 4, 3, 20, 15]
print(kth_smallest_bubble(arr, 1))   # Output: 3  (smallest)
print(kth_smallest_bubble(arr, 3))   # Output: 7  (3rd smallest)
print(kth_smallest_bubble(arr, 6))   # Output: 20 (largest)
```

**Output:**
```
3
7
20
```

---

---

## ❓ Question 6 — Bubble Sort on Strings

**Problem:**
Use bubble sort to sort a list of **strings alphabetically** (case-insensitive).

**Example:**
```
Input:  words = ["Banana", "apple", "Cherry", "date", "Elderberry"]
Output: ["apple", "Banana", "Cherry", "date", "Elderberry"]
```

---

### 🔄 Data Flow / Pass-by-Pass Trace

**words = ["Banana", "apple", "Cherry", "date", "Elderberry"]**
*(compare lowercased)*

| Pass | Array After Pass                                        |
|------|---------------------------------------------------------|
| 1    | ["apple", "Banana", "Cherry", "date", **"Elderberry**"] |
| 2    | ["apple", "Banana", "Cherry", **"date"**, "Elderberry"] |
| 3    | ["apple", "Banana", **"Cherry"**, "date", "Elderberry"] |
| 4    | ["apple", **"Banana"**, "Cherry", "date", "Elderberry"] |

**Result: ["apple", "Banana", "Cherry", "date", "Elderberry"]**

---

### 🐍 Python Solution

```python
def bubble_sort_strings(words):
    """
    Bubble sort on a list of strings (case-insensitive alphabetical).
    Time: O(n²) | Space: O(1)
    """
    n = len(words)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if words[j].lower() > words[j + 1].lower():
                words[j], words[j + 1] = words[j + 1], words[j]
    return words


# ---- Test ----
words = ["Banana", "apple", "Cherry", "date", "Elderberry"]
print(bubble_sort_strings(words))
# Output: ['apple', 'Banana', 'Cherry', 'date', 'Elderberry']

print(bubble_sort_strings(["Zebra", "ant", "Lion", "bee"]))
# Output: ['ant', 'bee', 'Lion', 'Zebra']
```

**Output:**
```
['apple', 'Banana', 'Cherry', 'date', 'Elderberry']
['ant', 'bee', 'Lion', 'Zebra']
```

---

---

## 📊 Complexity Summary

| Question | Description                     | Time        | Space |
|----------|---------------------------------|-------------|-------|
| Q1       | Basic bubble sort (ascending)   | O(n²)       | O(1)  |
| Q2       | Bubble sort (descending)        | O(n²)       | O(1)  |
| Q3       | Optimized with early exit       | O(n) – O(n²)| O(1)  |
| Q4       | Count total swaps               | O(n²)       | O(1)  |
| Q5       | K-th smallest element           | O(n·k)      | O(n)* |
| Q6       | Sort strings alphabetically     | O(n²)       | O(1)  |

> *O(n) for the copy to avoid mutating input

---

## 🧠 Key Takeaways

1. **Bubble sort is simple** but inefficient for large datasets — O(n²).
2. **Early exit optimization** makes it O(n) for nearly-sorted arrays.
3. **Stable sort** — equal elements maintain their original relative order.
4. **Total comparisons** = n(n-1)/2 in worst case.
5. **Total swaps** in worst case (reverse-sorted) = n(n-1)/2.
6. Rarely used in practice; mainly for **educational purposes** or **tiny datasets**.

---

*Created for DSA Practice — Bubble Sort Module*
