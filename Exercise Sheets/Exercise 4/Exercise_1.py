def merge_sort(z: list) -> list:
    length = len(z)
    if length <= 1:
        return z

    mid = len(z) // 2
    left_half = merge_sort(z[:mid])
    right_half = merge_sort(z[mid:])

    return merge(left_half, right_half)

def merge(left, right):
    sorted_list = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            sorted_list.append(left[i])
            i += 1
        else:
            sorted_list.append(right[j])
            j += 1

    # Append any remaining elements from either half
    sorted_list.extend(left[i:])
    sorted_list.extend(right[j:])
    return sorted_list

numbers = [38, 27, 43, 3, 9, 82, 10]
sorted_numbers = merge_sort(numbers)
print("Original:", numbers)
print("Sorted:", sorted_numbers)