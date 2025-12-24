"""
Algorithm 1: Naive Approach (Brute Force)
Finding Duplicate Elements in a Dataset
Time Complexity: O(n²)
Space Complexity: O(n)
"""

def find_duplicates_naive(data):
    """
    Find duplicate elements using brute force approach.
    
    Args:
        data: List of elements to search for duplicates
        
    Returns:
        List of duplicate elements (each duplicate appears once in result)
    """
    n = len(data)
    duplicates = []
    
    # Compare each element with every other element
    for i in range(n):
        # Skip if already identified as duplicate
        if data[i] in duplicates:
            continue
            
        # Check if current element appears again in the remaining array
        for j in range(i + 1, n):
            if data[i] == data[j]:
                duplicates.append(data[i])
                break
    
    return duplicates


def main():
    # Test Case 1: Small dataset
    test1 = [1, 2, 3, 2, 4, 5, 1]
    print("Test Case 1:")
    print(f"Input: {test1}")
    print(f"Duplicates: {find_duplicates_naive(test1)}\n")
    
    # Test Case 2: No duplicates
    test2 = [1, 2, 3, 4, 5]
    print("Test Case 2:")
    print(f"Input: {test2}")
    print(f"Duplicates: {find_duplicates_naive(test2)}\n")
    
    # Test Case 3: All duplicates
    test3 = [5, 5, 5, 5, 5]
    print("Test Case 3:")
    print(f"Input: {test3}")
    print(f"Duplicates: {find_duplicates_naive(test3)}\n")


if __name__ == "__main__":
    main()
