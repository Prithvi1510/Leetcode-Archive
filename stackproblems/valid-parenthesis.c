#include <stdio.h>
#include <stdbool.h>
#include <string.h>

char matchingBracket(char c) {
    switch (c) {
        case ')': return '(';
        case '}': return '{';
        case ']': return '[';
        default: return '\0';
    }
}


bool isValid(char* s) {
    int length = strlen(s);

    char *stack = (char*)malloc((length*sizeof(char)));
    int top = -1 ; 

    if(!stack){ 
        assert(false) ; 
    }

    for(int i = 0; s[i] != '\0'; i++){ 
        char currentChar = s[i]; 
        if(currentChar == '{' || currentChar == '[' || currentChar == '('){stack[++top] = currentChar ;}
        else if (s[i] == '}' || s[i] == ']' || s[i] == ')')
        {
            if(top == -1 || stack[top] != matchingBracket(currentChar)){ 
                free(stack); 
                return false; 
            }
            top--;
        }        
         
    }
    bool isValid = (top == -1); 
    free(stack); 
    return isValid;
}