
import numpy as np

# Read the number of elements
n = int(input())

# Read the integers
numbers = list(map(int, input().split()))

# Validate input
if n < 2 or n > 100 or len(numbers) != n:
    print("Invalid input")
else:
    # Create NumPy array
    arr = np.array(numbers)

    # Calculate maximum, minimum and mean
    print("Maximum:", np.max(arr))
    print("Minimum:", np.min(arr))
    print("Mean: {:.2f}".format(np.mean(arr)))

    # Display elements at indices 1, 3, 5, ...
    print("Elements at indices 1, 3, 5, ...:", arr[1::2])

    # Add 5 to every element using vectorization
    result = arr + 5

    print("Array after adding 5:", result)
