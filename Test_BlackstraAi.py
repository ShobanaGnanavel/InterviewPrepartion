def equilibrium_index(arr):
    total_sum = sum(arr)
    left_sum = 0

    for i, num in enumerate(arr):
        total_sum -= num  # now this is right sum
        if left_sum == total_sum:
            return i
        left_sum += num

    return None


print(equilibrium_index([1, 3, 5, 2, 2]))        # Output: 2
print(equilibrium_index([1, 3, 5, 2, 2, 5, 9]))  # Output: None
