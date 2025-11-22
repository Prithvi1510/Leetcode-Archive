

def mergeSort(arr) : 

    if(len(arr) <= 1 ): 
        return arr 
    
    mid = len(arr)//2 

    leftHalf = arr[:mid]
    rightHalf = arr[mid:]

    leftHalf = mergeSort(leftHalf)
    rightHalf = mergeSort(rightHalf)

    return merge(leftHalf , rightHalf)


def merge(left, right): 
    
    merged = []
    i , j = 0 , 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    # Append any remaining elements from the left list (if any)
    while i < len(left):
        merged.append(left[i])
        i += 1

    # Append any remaining elements from the right list (if any)
    while j < len(right):
        merged.append(right[j])
        j += 1

    return merged