def binary_search(arr, x):
    low = 0
    high = len(arr) - 1
    iterations = 0
    upper_bound = None  # Will hold element from the array (or None)

    while low <= high:
        iterations += 1
        mid = (low + high) // 2

        if arr[mid] >= x:
            # This is a valid candidate for upper bound
            upper_bound = arr[mid]
            high = mid - 1           # Keep searching left for a smaller one
        else:
            low = mid + 1            # Too small, go right

    return (iterations, upper_bound)


# Test the function
arr = [1.1, 2.5, 3.7, 4.2, 5.9, 6.3, 7.8, 8.4, 9.0, 10.5]

x = 5.6

iterations, upper_bound = binary_search(arr, x)
    
if upper_bound is not None:
        print(f"x = {x}: found upper bound = {upper_bound} in {iterations} iterations")
else:
        print(f"x = {x}: no upper bound in array (all elements < x), iterations = {iterations}")