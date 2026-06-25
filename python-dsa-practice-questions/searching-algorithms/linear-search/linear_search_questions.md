# 🔍 Linear Search — Practice Questions

> **Algorithm Type:** Searching  
> **Time Complexity:** O(n)  
> **Space Complexity:** O(1)  
> **Approach:** Sequential / Brute Force

---

## 📘 What is Linear Search?

Linear Search (also called **Sequential Search**) scans each element of a list one by one from the beginning until the target element is found or the list ends.

### Core Algorithm

```
ALGORITHM LinearSearch(arr, target):
    FOR i FROM 0 TO len(arr) - 1:
        IF arr[i] == target:
            RETURN i        ← Found! Return index
    RETURN -1               ← Not found
```

### Key Characteristics
| Property         | Value     |
|------------------|-----------|
| Best Case        | O(1)      |
| Worst Case       | O(n)      |
| Average Case     | O(n)      |
| Space Complexity | O(1)      |
| Stable           | Yes       |
| Works on sorted? | Not required |

---

---

## ❓ Question 1 — Basic Element Search

**Problem:**  
Given a list of integers, write a function `linear_search(arr, target)` that returns the **index** of the target element. If not found, return `-1`.

**Example:**
```
Input:  arr = [10, 25, 3, 47, 8, 91], target = 47
Output: 3

Input:  arr = [10, 25, 3, 47, 8, 91], target = 99
Output: -1
```

---

### 🔄 Data Flow / Pass-by-Pass Trace

**arr = [10, 25, 3, 47, 8, 91], target = 47**

| Pass | Index | Element | Element == Target? | Action         |
|------|-------|---------|---------------------|----------------|
| 1    | 0     | 10      | 10 == 47? ❌         | Move to next   |
| 2    | 1     | 25      | 25 == 47? ❌         | Move to next   |
| 3    | 2     | 3       | 3 == 47? ❌          | Move to next   |
| 4    | 3     | 47      | 47 == 47? ✅         | Return index 3 |

**Result: 3**

---

### 🐍 Python Solution

```python
def linear_search(arr, target):
    """
    Search for target in arr using linear search.
    Returns the index if found, else -1.
    """
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1


# ---- Test ----
arr = [10, 25, 3, 47, 8, 91]

print(linear_search(arr, 47))   # Output: 3
print(linear_search(arr, 99))   # Output: -1
print(linear_search(arr, 10))   # Output: 0
print(linear_search(arr, 91))   # Output: 5
```

**Output:**
```
3
-1
0
5
```

---

---

## ❓ Question 2 — Search in a String List

**Problem:**  
Given a list of **strings** (names), return the index of the first occurrence of the given name. Return `-1` if the name is not found. The search should be **case-insensitive**.

**Example:**
```
Input:  names = ["Alice", "Bob", "Charlie", "Diana", "Eve"], target = "charlie"
Output: 2

Input:  names = ["Alice", "Bob", "Charlie", "Diana", "Eve"], target = "frank"
Output: -1
```

---

### 🔄 Data Flow / Pass-by-Pass Trace

**names = ["Alice", "Bob", "Charlie", "Diana", "Eve"], target = "charlie"**

| Pass | Index | Element   | Lowercased Compare           | Match? | Action         |
|------|-------|-----------|------------------------------|--------|----------------|
| 1    | 0     | "Alice"   | "alice" == "charlie"? ❌      | No     | Move to next   |
| 2    | 1     | "Bob"     | "bob" == "charlie"? ❌        | No     | Move to next   |
| 3    | 2     | "Charlie" | "charlie" == "charlie"? ✅    | Yes    | Return index 2 |

**Result: 2**

---

### 🐍 Python Solution

```python
def search_name(names, target):
    """
    Case-insensitive linear search in a list of strings.
    Returns index of first match, else -1.
    """
    target = target.lower()
    for i in range(len(names)):
        if names[i].lower() == target:
            return i
    return -1


# ---- Test ----
names = ["Alice", "Bob", "Charlie", "Diana", "Eve"]

print(search_name(names, "charlie"))  # Output: 2
print(search_name(names, "ALICE"))    # Output: 0
print(search_name(names, "frank"))    # Output: -1
print(search_name(names, "Eve"))      # Output: 4
```

**Output:**
```
2
0
-1
4
```

---

---

## ❓ Question 3 — Find ALL Occurrences

**Problem:**  
Given a list that may contain **duplicate values**, return a list of **all indices** where the target appears. Return an empty list `[]` if not found.

**Example:**
```
Input:  arr = [5, 3, 7, 3, 9, 3, 1], target = 3
Output: [1, 3, 5]

Input:  arr = [5, 3, 7, 3, 9, 3, 1], target = 10
Output: []
```

---

### 🔄 Data Flow / Pass-by-Pass Trace

**arr = [5, 3, 7, 3, 9, 3, 1], target = 3**

| Pass | Index | Element | Element == 3? | Action              | `result` list so far |
|------|-------|---------|----------------|---------------------|----------------------|
| 1    | 0     | 5       | ❌              | Skip                | []                   |
| 2    | 1     | 3       | ✅              | Append index 1      | [1]                  |
| 3    | 2     | 7       | ❌              | Skip                | [1]                  |
| 4    | 3     | 3       | ✅              | Append index 3      | [1, 3]               |
| 5    | 4     | 9       | ❌              | Skip                | [1, 3]               |
| 6    | 5     | 3       | ✅              | Append index 5      | [1, 3, 5]            |
| 7    | 6     | 1       | ❌              | Skip                | [1, 3, 5]            |

**Result: [1, 3, 5]**

---

### 🐍 Python Solution

```python
def find_all_occurrences(arr, target):
    """
    Find all indices where target appears in arr.
    Returns a list of indices (empty list if not found).
    """
    result = []
    for i in range(len(arr)):
        if arr[i] == target:
            result.append(i)
    return result


# ---- Test ----
arr = [5, 3, 7, 3, 9, 3, 1]

print(find_all_occurrences(arr, 3))   # Output: [1, 3, 5]
print(find_all_occurrences(arr, 5))   # Output: [0]
print(find_all_occurrences(arr, 10))  # Output: []
```

**Output:**
```
[1, 3, 5]
[0]
[]
```

---

---

## ❓ Question 4 — Search in a List of Dictionaries

**Problem:**  
You are given a list of student records (as dictionaries). Each record has a `name` and `grade`. Write a function that searches for a student by **name** and returns their **grade**. Return `"Not Found"` if the student doesn't exist.

**Example:**
```
Input:
  students = [
      {"name": "Alice", "grade": "A"},
      {"name": "Bob",   "grade": "B+"},
      {"name": "Carol", "grade": "A-"},
      {"name": "Dave",  "grade": "C"},
  ]
  target = "Carol"

Output: "A-"
```

---

### 🔄 Data Flow / Pass-by-Pass Trace

**target = "Carol"**

| Pass | Index | Record                          | record["name"] == "Carol"? | Action              |
|------|-------|---------------------------------|----------------------------|---------------------|
| 1    | 0     | {"name":"Alice","grade":"A"}    | "Alice" == "Carol"? ❌      | Move to next        |
| 2    | 1     | {"name":"Bob","grade":"B+"}     | "Bob" == "Carol"? ❌        | Move to next        |
| 3    | 2     | {"name":"Carol","grade":"A-"}   | "Carol" == "Carol"? ✅      | Return grade "A-"   |

**Result: "A-"**

---

### 🐍 Python Solution

```python
def find_student_grade(students, target_name):
    """
    Search for a student by name in a list of dicts.
    Returns the student's grade, or "Not Found".
    """
    for student in students:
        if student["name"].lower() == target_name.lower():
            return student["grade"]
    return "Not Found"


# ---- Test ----
students = [
    {"name": "Alice", "grade": "A"},
    {"name": "Bob",   "grade": "B+"},
    {"name": "Carol", "grade": "A-"},
    {"name": "Dave",  "grade": "C"},
]

print(find_student_grade(students, "Carol"))   # Output: A-
print(find_student_grade(students, "bob"))     # Output: B+
print(find_student_grade(students, "Frank"))   # Output: Not Found
print(find_student_grade(students, "Alice"))   # Output: A
```

**Output:**
```
A-
B+
Not Found
A
```

---

---

## ❓ Question 5 — Count Target Occurrences

**Problem:**  
Given a list of integers and a target, return the **count** of how many times the target appears in the list.

**Example:**
```
Input:  arr = [4, 2, 4, 4, 1, 7, 4, 9], target = 4
Output: 4

Input:  arr = [4, 2, 4, 4, 1, 7, 4, 9], target = 6
Output: 0
```

---

### 🔄 Data Flow / Pass-by-Pass Trace

**arr = [4, 2, 4, 4, 1, 7, 4, 9], target = 4**

| Pass | Index | Element | Element == 4? | Count (before → after) |
|------|-------|---------|----------------|------------------------|
| 1    | 0     | 4       | ✅              | 0 → 1                  |
| 2    | 1     | 2       | ❌              | 1 → 1                  |
| 3    | 2     | 4       | ✅              | 1 → 2                  |
| 4    | 3     | 4       | ✅              | 2 → 3                  |
| 5    | 4     | 1       | ❌              | 3 → 3                  |
| 6    | 5     | 7       | ❌              | 3 → 3                  |
| 7    | 6     | 4       | ✅              | 3 → 4                  |
| 8    | 7     | 9       | ❌              | 4 → 4                  |

**Result: 4**

---

### 🐍 Python Solution

```python
def count_occurrences(arr, target):
    """
    Count how many times target appears in arr using linear search.
    Returns the count (0 if not found).
    """
    count = 0
    for element in arr:
        if element == target:
            count += 1
    return count


# ---- Test ----
arr = [4, 2, 4, 4, 1, 7, 4, 9]

print(count_occurrences(arr, 4))   # Output: 4
print(count_occurrences(arr, 2))   # Output: 1
print(count_occurrences(arr, 6))   # Output: 0
```

**Output:**
```
4
1
0
```

---

---

## ❓ Question 6 — Linear Search with Sentinel Optimization

**Problem:**  
Implement an **optimized linear search** using the **Sentinel method** — place the target at the end of the array to eliminate the boundary check in each iteration, reducing comparisons. Return the index if found in the original array, else `-1`.

**Example:**
```
Input:  arr = [15, 8, 23, 42, 6, 11], target = 23
Output: 2

Input:  arr = [15, 8, 23, 42, 6, 11], target = 99
Output: -1
```

---

### 🔄 Data Flow / Pass-by-Pass Trace

**Standard Search requires 2 checks per iteration:**  
`i < len(arr)` AND `arr[i] == target`

**Sentinel Search — only 1 check per iteration:**  
Place target at end → `arr[i] == target` is always eventually true

**arr = [15, 8, 23, 42, 6, 11], target = 23**  
After appending sentinel: `[15, 8, 23, 42, 6, 11, 23]`

| Pass | Index | Element | Element == 23? | Action                           |
|------|-------|---------|----------------|----------------------------------|
| 1    | 0     | 15      | ❌              | Move to next                     |
| 2    | 1     | 8       | ❌              | Move to next                     |
| 3    | 2     | 23      | ✅              | Stop. Index 2 < original length? |

Index 2 < 6 (original length)? ✅ → **Return 2**

**For target = 99:**  
After appending sentinel: `[15, 8, 23, 42, 6, 11, 99]`  
Loop finds 99 only at index 6 (the sentinel).  
Index 6 < 6 (original length)? ❌ → **Return -1**

---

### 🐍 Python Solution

```python
def sentinel_linear_search(arr, target):
    """
    Optimized linear search using sentinel technique.
    Avoids boundary check each iteration — only 1 comparison per pass.
    Returns index of target in original arr, else -1.
    """
    n = len(arr)
    arr_copy = arr + [target]   # Append sentinel (don't mutate original)
    i = 0

    while arr_copy[i] != target:
        i += 1

    # If we stopped at the sentinel position, element not in original
    if i < n:
        return i
    return -1


# ---- Test ----
arr = [15, 8, 23, 42, 6, 11]

print(sentinel_linear_search(arr, 23))   # Output: 2
print(sentinel_linear_search(arr, 15))   # Output: 0
print(sentinel_linear_search(arr, 11))   # Output: 5
print(sentinel_linear_search(arr, 99))   # Output: -1
```

**Output:**
```
2
0
5
-1
```

---

---

## 📊 Complexity Summary

| Question | Description                        | Time Complexity | Space Complexity |
|----------|------------------------------------|-----------------|------------------|
| Q1       | Basic index search                 | O(n)            | O(1)             |
| Q2       | Case-insensitive string search     | O(n)            | O(1)             |
| Q3       | Find all occurrences               | O(n)            | O(k)*            |
| Q4       | Search in list of dicts            | O(n)            | O(1)             |
| Q5       | Count occurrences                  | O(n)            | O(1)             |
| Q6       | Sentinel optimized search          | O(n)            | O(n)**           |

> *k = number of occurrences found  
> **Due to creating a copy with the sentinel appended

---

## 🧠 Key Takeaways

1. **Linear Search works on unsorted data** — no preprocessing needed.
2. **Best case O(1):** Target is the first element.
3. **Worst case O(n):** Target is at the last position or not present.
4. **Sentinel optimization** reduces comparisons per iteration from 2 → 1.
5. **For sorted data**, prefer **Binary Search** (O(log n)).
6. **Practical use:** Small lists, unsorted data, or one-time lookups.

---

*Created for DSA Practice — Linear Search Module*
