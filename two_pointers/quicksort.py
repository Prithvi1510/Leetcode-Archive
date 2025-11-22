def quicksort(nums, left, right):
    i, j = left, right
    pivot = nums[(left + right) // 2]

    while i <= j:
        while nums[i] < pivot:
            i += 1
        while nums[j] > pivot:
            j -= 1

        if i <= j:
            nums[i], nums[j] = nums[j], nums[i]
            i += 1
            j -= 1

    if left < j:
        quicksort(nums, left, j)
    if i < right:
        quicksort(nums, i, right)


nums = [3, 6, 8, 10, 1, 2, 1]
quicksort(nums, 0, len(nums) - 1)
print(nums)  # Output will be [1, 1, 2, 3, 6, 8, 10]
