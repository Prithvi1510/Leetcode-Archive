#include <stdio.h>
#include <stdlib.h>
#include <limits.h>

// // Structure to represent the MinStack
typedef struct {
    int *stack;
    int *minstack;
    int top;
    int capacity;
} MinStack;

MinStack* minStackCreate() {
    MinStack* obj = (MinStack*)malloc(sizeof(MinStack));
    obj->capacity = 4; // Start with a small initial capacity
    obj->stack = (int*)malloc(obj->capacity * sizeof(int));
    obj->minstack = (int*)malloc(obj->capacity * sizeof(int));
    obj->top = -1;
    return obj;
}

void resizeIfFull(MinStack* obj) {
    if (obj->top == obj->capacity - 1) {
        obj->capacity *= 2;
        obj->stack = (int*)realloc(obj->stack, obj->capacity * sizeof(int));
        obj->minstack = (int*)realloc(obj->minstack, obj->capacity * sizeof(int));
    }
}

void minStackPush(MinStack* obj, int val) {
    resizeIfFull(obj);
    obj->top++;
    obj->stack[obj->top] = val;
    if (obj->top == 0) {
        obj->minstack[obj->top] = val;
    } else {
        obj->minstack[obj->top] = (val < obj->minstack[obj->top - 1]) ? val : obj->minstack[obj->top - 1];
    }
}

void minStackPop(MinStack* obj) {
    if (obj->top > -1) {
        obj->top--;
    }
}

int minStackTop(MinStack* obj) {
    if (obj->top > -1) {
        return obj->stack[obj->top];
    }
    return -1; 
}

int minStackGetMin(MinStack* obj) {
    if (obj->top > -1) {
        return obj->minstack[obj->top];
    }
    return INT_MAX; // Handle empty stack case
}

// Function to free the allocated memory
void minStackFree(MinStack* obj) {
    free(obj->stack);
    free(obj->minstack);
    free(obj);
}


// typedef struct {
//     int val;
//     int min;
// } data_t;

// typedef struct {
//     int capacity;
//     int size;
//     data_t *buf;
// } MinStack;

// #define min(a, b) ({ \
//     __typeof__(a) _a = a; \
//     __typeof__(b) _b = b; \
//     (_a < _b) ? _a : _b; \
// })

// MinStack* minStackCreate() {
//     MinStack* obj = malloc(sizeof(MinStack));
//     const int capacity = 30000;

//     obj->capacity = capacity;
//     obj->size = 0;
//     obj->buf = (data_t *)malloc(sizeof(*obj->buf) * (capacity + 1)) + 1;
//     obj->buf[-1].min = INT_MAX;
    
//     return obj;
// }

// static void minStackResize(MinStack* obj, int size) {
//     obj->capacity = size;
//     obj->buf = (data_t *)realloc(obj->buf - 1, sizeof(*obj->buf) * (size + 1)) + 1;
// }

// void minStackPush(MinStack* obj, int val) {
//     if (obj->size == obj->capacity)
//         minStackResize(obj, obj->capacity << 1);
    
//     const int idx = obj->size;
//     obj->size++;
//     obj->buf[idx] = (data_t){ .val = val, .min = min(val, obj->buf[idx-1].min) };
// }

// void minStackPop(MinStack* obj) {
//     obj->size--;
// }

// int minStackTop(MinStack* obj) {
//     return obj->buf[obj->size-1].val;
// }

// int minStackGetMin(MinStack* obj) {
//     return obj->buf[obj->size-1].min;
// }

// void minStackFree(MinStack* obj) {
//     free(obj->buf - 1);

//     obj->buf = NULL;
//     free(obj);
// }


// Example usage
// int main() {
//     MinStack* minStack = minStackCreate();
//     minStackPush(minStack, -2);
//     minStackPush(minStack, 0);
//     minStackPush(minStack, -3);
//     printf("Minimum: %d\n", minStackGetMin(minStack)); // Returns -3
//     minStackPop(minStack);
//     printf("Top: %d\n", minStackTop(minStack)); // Returns 0
//     printf("Minimum: %d\n", minStackGetMin(minStack)); // Returns -2
//     minStackFree(minStack);
//     return 0;
// }
