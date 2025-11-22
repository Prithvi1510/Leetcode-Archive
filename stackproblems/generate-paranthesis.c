#include <stdio.h>
#include <stdlib.h>
#include <string.h>

void append(char ***array, int *size, char *string) {
    *array = realloc(*array, (*size + 1) * sizeof(char *));
    (*array)[*size] = string;
    (*size)++;
}

void generateString(int open, int close, char *string, int n, char ***res, int *resSize) {
    if (strlen(string) == 2 * n) {
        char *validString = strdup(string);  
        append(res, resSize, validString);
        return;
    }

    if (open < n) {
        char *newString = malloc((strlen(string) + 2) * sizeof(char));
        strcpy(newString, string);
        strcat(newString, "(");
        generateString(open + 1, close, newString, n, res, resSize);
        free(newString);
    }

    if (close < open) {
        char *newString = malloc((strlen(string) + 2) * sizeof(char));
        strcpy(newString, string);
        strcat(newString, ")");
        generateString(open, close + 1, newString, n, res, resSize);
        free(newString);
    }
}

char **generateParenthesis(int n, int *returnSize) {
    char **res = NULL;
    *returnSize = 0;

    char *initialString = malloc(1 * sizeof(char));
    initialString[0] = '\0';  // Initialize with an empty string

    generateString(0, 0, initialString, n, &res, returnSize);
    free(initialString);

    return res;
}

void freeResults(char **results, int size) {
    for (int i = 0; i < size; i++) {
        free(results[i]);
    }
    free(results);
}
