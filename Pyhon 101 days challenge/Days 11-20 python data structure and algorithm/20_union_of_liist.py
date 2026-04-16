def union_of_lists(list1: list, list2: list) -> set:
    # Convert lists to sets
    set1 = set(list1)
    set2 = set(list2)
    # Calculate the union
    union_set = set1 | set2
    return union_set

list1 = [2, 8, 5, 10, 7]
list2 = [1, 2, 4, 8, 10, 9]

# Get the union of the two lists
result = union_of_lists(list1, list2)
print(result)