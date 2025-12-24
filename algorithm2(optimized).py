"""
Algorithm 2: Optimized Approach (Hash Set)
Finding Duplicate Elements in a Dataset
Time Complexity: O(n)
Space Complexity: O(n)
"""

def find_duplicates_optimized(data):
    """
    Find duplicate elements using hash set approach.
    
    Args:
        data: List of elements to search for duplicates
        
    Returns:
        List of duplicate elements (each duplicate appears once in result)
    """
    seen = set()
    duplicates = set()
    
    # Single pass through the data
    for element in data:
        if element in seen:
            duplicates.add(element)
        else:
            seen.add(element)
    
    return list(duplicates)


def main():
    # Test Case 1: Small dataset
    test1 = [1, 2, 3, 2, 4, 5, 1]
    print("Test Case 1:")
    print(f"Input: {test1}")
    print(f"Duplicates: {sorted(find_duplicates_optimized(test1))}\n")
    
    # Test Case 2: No duplicates
    test2 = [1, 2, 3, 4, 5]
    print("Test Case 2:")
    print(f"Input: {test2}")
    print(f"Duplicates: {find_duplicates_optimized(test2)}\n")
    
    # Test Case 3: All duplicates
    test3 = [5, 5, 5, 5, 5]
    print("Test Case 3:")
    print(f"Input: {test3}")
    print(f"Duplicates: {find_duplicates_optimized(test3)}\n")


if __name__ == "__main__":
    main()
