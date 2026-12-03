def count_comparisons_linear_search(arr, target):
    """
    arr:    a list of numbers
    target: the value being searched for

    Returns:
        (found, comparisons): found is True if target is in arr, False
        otherwise. comparisons is the number of element-to-target
        comparisons actually performed (stop as soon as a match is
        found -- don't keep scanning).
    """
    # TODO: Implement a left-to-right linear scan, counting comparisons.
    pass

    found = False
    comparisons = 0
    
    for i in arr:
        comparisons += 1
        if i == target:
            found = True
            break
    return (found,comparisons)
    
def count_comparisons_binary_search(sorted_arr, target):
    """
    sorted_arr: a list of numbers, already sorted ascending
    target:     the value being searched for

    Returns:
        (found, comparisons): same shape as count_comparisons_linear_search,
        but using binary search -- each comparison must actually halve
        the remaining search space.
    """
    # TODO: Implement binary search from Theory, counting one
    # comparison per midpoint check.
    pass

    found = False
    comparisons = 0
    low = 0
    high = len(sorted_arr) - 1
    
    while low <= high: 
        mid = (low + high) // 2
        comparisons += 1
        if sorted_arr[mid] == target:
            found = True
            break
        elif sorted_arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return (found, comparisons)
