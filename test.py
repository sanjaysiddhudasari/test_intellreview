def binary_search(arr, target):
    """
    Performs a binary search on a sorted list.
    Returns the index of the target if found, otherwise returns -1.
    """
    left = 0
    right = len(arr) - 1

    while left <= right:
        # Calculate the middle index
        mid = (left + right) // 2
        
        # Check if the target is present at the mid index
        if arr[mid] == target:
            return mid
        
        # If target is smaller, ignore the right half
        elif arr[mid] > target:
            right = mid - 1
            
        # If target is larger, ignore the left half
        else:
            left = mid + 1

    # Target element was not present in the list
    return -1

# Example usage:
# The input array MUST be sorted
numbers = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
target_val = 23

result = binary_search(numbers, target_val)

if result != -1:
    print(f"Element found at index: {result}")
else:
    print("Element not found in the list")
