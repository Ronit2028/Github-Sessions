# 🔍 Binary Search — Practice Questions

> **Algorithm Type:** Searching (Divide & Conquer)
> **Time Complexity:** O(log n)
> **Space Complexity:** O(1) iterative / O(log n) recursive
> **Pre-Condition:** Array MUST be sorted

---

## 📘 What is Binary Search?

Binary Search repeatedly **divides the search space in half** by comparing the target with the **middle element**. At each step it discards the half that cannot contain the target, dramatically reducing comparisons compared to Linear Search.

### Core Algorithm (Iterative)

```
ALGORITHM BinarySearch(arr, target):
    low  ← 0
    high ← len(arr) - 1

    WHILE low <= high:
        mid ← (low + high) // 2

        IF arr[mid] == target:
            RETURN mid          ← Found!
        ELSE IF arr[mid] < target:
            low ← mid + 1      ← Search right half
        ELSE:
            high ← mid - 1     ← Search left half

    RETURN -1                   ← Not found
```

### Key Characteristics

| Property           | Iterative | Recursive    |
|--------------------|-----------|--------------|
| Time (Best)        | O(1)      | O(1)         |
| Time (Worst/Avg)   | O(log n)  | O(log n)     |
| Space Complexity   | O(1)      | O(log n)     |
| Requires Sorted?   | ✅ Yes    | ✅ Yes       |
| In-place?          | ✅ Yes    | ✅ Yes       |

---

---

## ❓ Question 1 — Basic Binary Search (Iterative)

**Problem:**
Given a **sorted** list of integers, write an iterative function `binary_search(arr, target)` that returns the **index** of the target element. Return `-1` if not found.

**Example:**
```
Input:  arr = [2, 5, 8, 12, 16, 23, 38, 45, 56, 72], target = 23
Output: 5

Input:  arr = [2, 5, 8, 12, 16, 23, 38, 45, 56, 72], target = 10
Output: -1
```

---

### 🔄 Data Flow / Pass-by-Pass Trace

**arr = [2, 5, 8, 12, 16, 23, 38, 45, 56, 72], target = 23**
*(indices 0 through 9)*

| Pass | low | high | mid | arr[mid] | Comparison         | Action              |
|------|-----|------|-----|----------|---------------------|---------------------|
| 1    | 0   | 9    | 4   | 16       | 16 < 23 → go right  | low = mid+1 = 5     |
| 2    | 5   | 9    | 7   | 45       | 45 > 23 → go left   | high = mid-1 = 6    |
| 3    | 5   | 6    | 5   | 23       | 23 == 23 ✅          | Return index **5**  |

**Result: 5** (found in 3 passes instead of 6 with linear search)

---

### 🐍 Python Solution

```python
def binary_search(arr, target):
    """
    Iterative binary search on a sorted list.
    Returns the index of target, or -1 if not found.
    """
    low  = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1      # target in right half
        else:
            high = mid - 1     # target in left half

    return -1


# ---- Test ----
arr = [2, 5, 8, 12, 16, 23, 38, 45, 56, 72]

print(binary_search(arr, 23))   # Output: 5
print(binary_search(arr, 2))    # Output: 0
print(binary_search(arr, 72))   # Output: 9
print(binary_search(arr, 10))   # Output: -1
```

**Output:**
```
5
0
9
-1
```

---

---

## ❓ Question 2 — Binary Search (Recursive)

**Problem:**
Implement binary search **recursively**. The function should accept `arr`, `target`, `low`, and `high` as parameters and return the index of the target, or `-1` if not found.

**Example:**
```
Input:  arr = [1, 3, 7, 15, 22, 30, 44, 58], target = 30
Output: 5
```

---

### 🔄 Data Flow / Pass-by-Pass Trace

**arr = [1, 3, 7, 15, 22, 30, 44, 58], target = 30**
*(indices 0 through 7)*

| Call Depth | low | high | mid | arr[mid] | Comparison         | Next Call             |
|------------|-----|------|-----|----------|---------------------|-----------------------|
| 1          | 0   | 7    | 3   | 15       | 15 < 30 → right     | recurse(4, 7)         |
| 2          | 4   | 7    | 5   | 30       | 30 == 30 ✅          | Return index **5**    |

**Call Stack:**
```
binary_search_recursive(arr, 30, 0, 7)
  └─ binary_search_recursive(arr, 30, 4, 7)
       └─ return 5  ✅
```

---

### 🐍 Python Solution

```python
def binary_search_recursive(arr, target, low, high):
    """
    Recursive binary search on a sorted list.
    Returns index of target, or -1 if not found.
    """
    # Base case: search space exhausted
    if low > high:
        return -1

    mid = (low + high) // 2

    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binary_search_recursive(arr, target, mid + 1, high)
    else:
        return binary_search_recursive(arr, target, low, mid - 1)


# ---- Test ----
arr = [1, 3, 7, 15, 22, 30, 44, 58]

print(binary_search_recursive(arr, 30, 0, len(arr)-1))   # Output: 5
print(binary_search_recursive(arr, 1,  0, len(arr)-1))   # Output: 0
print(binary_search_recursive(arr, 58, 0, len(arr)-1))   # Output: 7
print(binary_search_recursive(arr, 99, 0, len(arr)-1))   # Output: -1
```

**Output:**
```
5
0
7
-1
```

---

---

## ❓ Question 3 — Find First Occurrence (Leftmost Index)

**Problem:**
A sorted array may contain **duplicate values**. Write a function that returns the index of the **first (leftmost) occurrence** of the target. Return `-1` if not found.

**Example:**
```
Input:  arr = [1, 2, 4, 4, 4, 7, 9, 9, 11], target = 4
Output: 2   ← first occurrence at index 2

Input:  arr = [1, 2, 4, 4, 4, 7, 9, 9, 11], target = 9
Output: 6
```

---

### 🔄 Data Flow / Pass-by-Pass Trace

**arr = [1, 2, 4, 4, 4, 7, 9, 9, 11], target = 4**
*(indices 0 through 8)*

| Pass | low | high | mid | arr[mid] | Action                                  | result |
|------|-----|------|-----|----------|-----------------------------------------|--------|
| 1    | 0   | 8    | 4   | 4        | Match! But check left → high = mid-1=3  | 4      |
| 2    | 0   | 3    | 1   | 2        | 2 < 4 → go right → low = mid+1 = 2     | 4      |
| 3    | 2   | 3    | 2   | 4        | Match! But check left → high = mid-1=1  | 2      |
| 4    | 2   | 1    | —   | —        | low > high → stop                       | 2      |

**Result: 2** (first occurrence)

---

### 🐍 Python Solution

```python
def first_occurrence(arr, target):
    """
    Binary search to find the first (leftmost) occurrence of target.
    Returns index, or -1 if not found.
    """
    low, high = 0, len(arr) - 1
    result = -1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == target:
            result = mid          # Record this match
            high = mid - 1        # Keep searching LEFT for earlier occurrence
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return result


# ---- Test ----
arr = [1, 2, 4, 4, 4, 7, 9, 9, 11]

print(first_occurrence(arr, 4))    # Output: 2
print(first_occurrence(arr, 9))    # Output: 6
print(first_occurrence(arr, 1))    # Output: 0
print(first_occurrence(arr, 5))    # Output: -1
```

**Output:**
```
2
6
0
-1
```

---

---

## ❓ Question 4 — Find Last Occurrence (Rightmost Index)

**Problem:**
Similar to Q3, but return the index of the **last (rightmost) occurrence** of the target.

**Example:**
```
Input:  arr = [1, 2, 4, 4, 4, 7, 9, 9, 11], target = 4
Output: 4   ← last occurrence at index 4

Input:  arr = [1, 2, 4, 4, 4, 7, 9, 9, 11], target = 9
Output: 7
```

---

### 🔄 Data Flow / Pass-by-Pass Trace

**arr = [1, 2, 4, 4, 4, 7, 9, 9, 11], target = 4**
*(indices 0 through 8)*

| Pass | low | high | mid | arr[mid] | Action                                   | result |
|------|-----|------|-----|----------|------------------------------------------|--------|
| 1    | 0   | 8    | 4   | 4        | Match! But check right → low = mid+1 = 5 | 4      |
| 2    | 5   | 8    | 6   | 9        | 9 > 4 → go left → high = mid-1 = 5      | 4      |
| 3    | 5   | 5    | 5   | 7        | 7 > 4 → go left → high = mid-1 = 4      | 4      |
| 4    | 5   | 4    | —   | —        | low > high → stop                        | 4      |

**Result: 4** (last occurrence)

---

### 🐍 Python Solution

```python
def last_occurrence(arr, target):
    """
    Binary search to find the last (rightmost) occurrence of target.
    Returns index, or -1 if not found.
    """
    low, high = 0, len(arr) - 1
    result = -1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == target:
            result = mid          # Record this match
            low = mid + 1         # Keep searching RIGHT for later occurrence
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return result


# ---- Test ----
arr = [1, 2, 4, 4, 4, 7, 9, 9, 11]

print(last_occurrence(arr, 4))    # Output: 4
print(last_occurrence(arr, 9))    # Output: 7
print(last_occurrence(arr, 11))   # Output: 8
print(last_occurrence(arr, 5))    # Output: -1
```

**Output:**
```
4
7
8
-1
```

---

---

## ❓ Question 5 — Count Occurrences of Target

**Problem:**
Given a sorted array with possible duplicates, use binary search to efficiently count how many times the target appears. (Do NOT use a linear scan — use first & last occurrence.)

**Example:**
```
Input:  arr = [1, 2, 4, 4, 4, 7, 9, 9, 11], target = 4
Output: 3

Input:  arr = [1, 2, 4, 4, 4, 7, 9, 9, 11], target = 9
Output: 2

Input:  arr = [1, 2, 4, 4, 4, 7, 9, 9, 11], target = 6
Output: 0
```

---

### 🔄 Data Flow / Pass-by-Pass Trace

**arr = [1, 2, 4, 4, 4, 7, 9, 9, 11], target = 4**

**Step 1:** Find first occurrence of 4 → index **2** (see Q3)
**Step 2:** Find last occurrence of 4  → index **4** (see Q4)
**Step 3:** count = last - first + 1 = 4 - 2 + 1 = **3**

| Step | Operation                    | Result |
|------|------------------------------|--------|
| 1    | first_occurrence(arr, 4)     | 2      |
| 2    | last_occurrence(arr, 4)      | 4      |
| 3    | count = 4 - 2 + 1            | **3**  |

---

### 🐍 Python Solution

```python
def first_occurrence(arr, target):
    low, high, result = 0, len(arr) - 1, -1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            result = mid
            high = mid - 1
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return result

def last_occurrence(arr, target):
    low, high, result = 0, len(arr) - 1, -1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            result = mid
            low = mid + 1
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return result

def count_occurrences(arr, target):
    """
    Count occurrences of target in a sorted array using binary search.
    Time Complexity: O(log n) — much better than O(n) linear scan.
    """
    first = first_occurrence(arr, target)
    if first == -1:
        return 0   # target not in array at all
    last = last_occurrence(arr, target)
    return last - first + 1


# ---- Test ----
arr = [1, 2, 4, 4, 4, 7, 9, 9, 11]

print(count_occurrences(arr, 4))    # Output: 3
print(count_occurrences(arr, 9))    # Output: 2
print(count_occurrences(arr, 1))    # Output: 1
print(count_occurrences(arr, 6))    # Output: 0
```

**Output:**
```
3
2
1
0
```

---

---

## ❓ Question 6 — Find the Peak Element

**Problem:**
A **peak element** is one that is strictly greater than its neighbours. Given an unsorted array (but guaranteed to have a peak), use a binary-search-style approach to find the index of **any** peak element in O(log n) time.

**Example:**
```
Input:  arr = [1, 3, 20, 4, 1, 0]
Output: 2   (arr[2] = 20 > arr[1] = 3 and arr[2] = 20 > arr[3] = 4)

Input:  arr = [5, 10, 20, 15, 7]
Output: 2
```

---

### 🔄 Data Flow / Pass-by-Pass Trace

**arr = [1, 3, 20, 4, 1, 0]** *(indices 0–5)*

| Pass | low | high | mid | arr[mid] | arr[mid-1] | arr[mid+1] | Decision                        |
|------|-----|------|-----|----------|------------|------------|---------------------------------|
| 1    | 0   | 5    | 2   | 20       | 3          | 4          | 20 > 3 AND 20 > 4 → Peak! ✅   |

**Result: index 2** (found in 1 pass!)

**arr = [1, 2, 1, 3, 5, 6, 4]** *(harder trace)*

| Pass | low | high | mid | arr[mid] | arr[mid+1] | Decision                |
|------|-----|------|-----|----------|------------|-------------------------|
| 1    | 0   | 6    | 3   | 3        | 5          | 5 > 3 → move right      |
| 2    | 4   | 6    | 5   | 6        | 4          | 6 > 4 AND 6 > 5 → Peak ✅ |

**Result: index 5**

---

### 🐍 Python Solution

```python
def find_peak_element(arr):
    """
    Find any peak element using binary search (O(log n)).
    A peak is strictly greater than its neighbours.
    Edge elements only need to beat one neighbour.
    """
    low, high = 0, len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        # Check if mid is a peak
        left_ok  = (mid == 0 or arr[mid] > arr[mid - 1])
        right_ok = (mid == len(arr) - 1 or arr[mid] > arr[mid + 1])

        if left_ok and right_ok:
            return mid                  # Peak found!
        elif mid > 0 and arr[mid - 1] > arr[mid]:
            high = mid - 1              # Peak is in left half
        else:
            low = mid + 1               # Peak is in right half

    return -1


# ---- Test ----
arr1 = [1, 3, 20, 4, 1, 0]
arr2 = [5, 10, 20, 15, 7]
arr3 = [1, 2, 1, 3, 5, 6, 4]

print(find_peak_element(arr1))   # Output: 2  (value: 20)
print(find_peak_element(arr2))   # Output: 2  (value: 20)
print(find_peak_element(arr3))   # Output: 5  (value: 6)
```

**Output:**
```
2
2
5
```

---

---

## 📊 Complexity Summary

| Question | Description                         | Time Complexity | Space Complexity |
|----------|-------------------------------------|-----------------|------------------|
| Q1       | Basic binary search (iterative)     | O(log n)        | O(1)             |
| Q2       | Binary search (recursive)           | O(log n)        | O(log n)*        |
| Q3       | First / leftmost occurrence         | O(log n)        | O(1)             |
| Q4       | Last / rightmost occurrence         | O(log n)        | O(1)             |
| Q5       | Count occurrences (via Q3 + Q4)     | O(log n)        | O(1)             |
| Q6       | Find peak element                   | O(log n)        | O(1)             |

> *Recursive call stack depth = O(log n)

---

## ⚡ Binary Search vs Linear Search

| Feature              | Linear Search | Binary Search |
|----------------------|---------------|---------------|
| Works on unsorted?   | ✅ Yes        | ❌ No         |
| Time Complexity      | O(n)          | O(log n)      |
| Space Complexity     | O(1)          | O(1)          |
| For 1M elements      | ~1,000,000 ops | ~20 ops      |
| For 1B elements      | ~1,000,000,000 | ~30 ops      |

---

## 🧠 Key Takeaways

1. **Binary Search requires a sorted array** — always check this precondition.
2. **Each pass eliminates half the search space** — hence O(log n).
3. **Avoid integer overflow**: use `mid = low + (high - low) // 2` in other languages (Python handles big ints natively).
4. **`low <= high`** (not `<`) ensures single-element arrays are handled correctly.
5. **Variants (first/last occurrence)** extend the basic algorithm by continuing to search after a match.
6. **Binary search applies beyond sorted arrays** — e.g., finding peaks, rotation points, and answer-space problems.

---

*Created for DSA Practice — Binary Search Module*
