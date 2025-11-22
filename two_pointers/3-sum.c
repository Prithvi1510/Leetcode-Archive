#include<stdio.h>
#include<stdlib.h>

// void quicksort(int* nums, int left, int right) {
//     int i = left, j = right;
//     int pivot = nums[(left + right) / 2];
    
//     while (i <= j) {
//         while (nums[i] < pivot) i++;
//         while (nums[j] > pivot) j--;
        
//         if (i <= j) {
//             int temp = nums[i];
//             nums[i] = nums[j];
//             nums[j] = temp;
//             i++;
//             j--;
//         }
//     }
    
//     if (left < j) quicksort(nums, left, j);
//     if (i < right) quicksort(nums, i, right);
// }

void swap(int* p1, int* p2)
{
    int temp;
    temp = *p1;
    *p1 = *p2;
    *p2 = temp;
}

int partition(int* arr, int low, int high)
{
    int pivot = arr[high];
    int i = (low - 1);

    for (int j = low; j <= high; j++) {
        
        if (arr[j] < pivot) {
            i++;
            swap(&arr[i], &arr[j]);
        }
    }
    swap(&arr[i + 1], &arr[high]);
    return (i + 1);
}


void quickSort(int* arr, int low, int high)
{
    
    if (low < high) {
        int pi = partition(arr, low, high);
        quickSort(arr, low, pi - 1);
        quickSort(arr, pi + 1, high);
    }
}