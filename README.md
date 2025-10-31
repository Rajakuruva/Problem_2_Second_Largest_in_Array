#  Problem 2 — Find the Second Largest Element in an Array

##  Problem Statement
Given an array of integers, find the **second largest element** without using any built-in sorting methods like `sorted()` or `sort()`.

If the array has fewer than two **distinct** elements, return an appropriate message.

---

##  Approach

### **Method 1: Single Pass Traversal**
1. Initialize two variables:  
   `first = second = float('-inf')`
2. Traverse each element in the array:
   - If the element is greater than `first`, update both:
     - `second = first`
     - `first = element`
   - Else if it’s greater than `second` and not equal to `first`, update `second`.
3. Return `second` as the second largest number.

---

##  Time & Space Complexity
- **Time Complexity:** O(n) — single traversal  
- **Space Complexity:** O(1) — only two variables used

---

##  Code
```python
def find_second_largest(array):
    if len(set(array)) < 2:
        return "Please provide at least two distinct values"
    
    first = second = float('-inf')
    
    for num in array:
        if num > first:
            second = first
            first = num
        elif num > second and num != first:
            second = num
    
    return second


#  Test Cases
array_1 = [10, 4, 3, 50, 23, 90]       # Normal case
array_2 = [5, 5, 5, 5]                  # All same values
array_3 = [12]                          # Single element
array_4 = []                            # Empty list
array_5 = [-1, -2, -3, -4]              # Negative values

print("Case1:", find_second_largest(array_1))  # ➜ 50
print("Case2:", find_second_largest(array_2))  # ➜ Please provide at least two distinct values
print("Case3:", find_second_largest(array_3))  # ➜ Please provide at least two distinct values
print("Case4:", find_second_largest(array_4))  # ➜ Please provide at least two distinct values
print("Case5:", find_second_largest(array_5))  # ➜ -2

```