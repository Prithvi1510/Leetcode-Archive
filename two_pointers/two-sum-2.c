#include <stdio.h>
#include <stdlib.h>

// Function to find two numbers that add up to the target
int* twoSum(int* numbers, int numbersSize, int target, int* returnSize) {
    int* result = (int*)malloc(2 * sizeof(int));
    if (result == NULL) {
        *returnSize = 0;
        return NULL;
    }

    int left = 0;
    int right = numbersSize - 1;

    while (left < right) {
        int currentSum = numbers[left] + numbers[right];

        if (currentSum == target) {
            result[0] = left + 1;  // 1-based index
            result[1] = right + 1; // 1-based index
            *returnSize = 2;
            return result;
        }
        if (currentSum > target) {
            right--;
        } else {
            left++;
        }
    }

    *returnSize = 0;
    free(result);
    return NULL;
}

// Main function with test cases
int main() {
    // Test case 1
    int numbers1[] = {3, 24, 50, 79, 88, 150, 345};
    int target1 = 200;
    int returnSize1;
    int* result1 = twoSum(numbers1, 7, target1, &returnSize1);

    if (result1 != NULL && returnSize1 == 2) {
        printf("Test Case 1 - Indices: %d, %d\n", result1[0], result1[1]);
        free(result1);
    } else {
        printf("Test Case 1 - No solution found.\n");
    }

    // Test case 2
    int numbers2[] = {2, 7, 11, 15};
    int target2 = 9;
    int returnSize2;
    int* result2 = twoSum(numbers2, 4, target2, &returnSize2);

    if (result2 != NULL && returnSize2 == 2) {
        printf("Test Case 2 - Indices: %d, %d\n", result2[0], result2[1]);
        free(result2);
    } else {
        printf("Test Case 2 - No solution found.\n");
    }

    // Test case 3
    int numbers3[] = {1, 2, 3, 4, 4, 9, 56, 90};
    int target3 = 8;
    int returnSize3;
    int* result3 = twoSum(numbers3, 8, target3, &returnSize3);

    if (result3 != NULL && returnSize3 == 2) {
        printf("Test Case 3 - Indices: %d, %d\n", result3[0], result3[1]);
        free(result3);
    } else {
        printf("Test Case 3 - No solution found.\n");
    }

    // Test case 4
    int numbers4[] = {5, 25, 75};
    int target4 = 100;
    int returnSize4;
    int* result4 = twoSum(numbers4, 3, target4, &returnSize4);

    if (result4 != NULL && returnSize4 == 2) {
        printf("Test Case 4 - Indices: %d, %d\n", result4[0], result4[1]);
        free(result4);
    } else {
        printf("Test Case 4 - No solution found.\n");
    }

    return 0;
}
