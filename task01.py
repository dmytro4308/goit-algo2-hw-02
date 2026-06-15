def find_min_max(arr):
    # Base case 1: if the array has only one element
    if len(arr) == 1:
        return (arr[0], arr[0])
    
    # Base case 2: if the array has two elements
    if len(arr) == 2:
        return (min(arr[0], arr[1]), max(arr[0], arr[1]))
    
    # Divide: find the midpoint and split the array
    mid = len(arr) // 2
    left_min, left_max = find_min_max(arr[:mid])
    right_min, right_max = find_min_max(arr[mid:])
    
    # Conquer: combine the results
    overall_min = min(left_min, right_min)
    overall_max = max(left_max, right_max)
    
    return (overall_min, overall_max)

# Example usage:
array = [6, 1, 10, 4, -2, 8, 8, -7, 3] 
result = find_min_max(array)
print(f"Min and Max: {result}")  