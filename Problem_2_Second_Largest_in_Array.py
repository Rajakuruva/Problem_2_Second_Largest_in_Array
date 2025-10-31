# Find second largest element
def find_second_largest_element(array_data):
    if len(set(array_data)) < 2:
        return "Please provide at least two distinct values"
    x
    first = second = float('-inf')
    
    for num in array_data:
        if num > first:
            second = first
            first = num
        elif num > second and num != first:
            second = num
    
    return second

array_1 = [10, 4, 3, 50, 23, 90]
array_2 = [5, 5, 5, 5]
array_3 = [12]
array_4 = []
array_5 = [-1, -2, -3, -4]
print("Case1: Second largest value : ", find_second_largest_element(array_1))
print("Case2: Second largest value : ", find_second_largest_element(array_2))
print("Case3: Second largest value : ", find_second_largest_element(array_3))
print("Case4: Second largest value : ", find_second_largest_element(array_4))
print("Case5: Second largest value : ", find_second_largest_element(array_5))

# Time Complexity: O(n)
# Space Complextity: O(1)