#include "stdio.h"
#include "stdbool.h"
#include "ctype.h"

bool isAlnum(char c){ 
     return (c >= 'A' && c <= 'Z') || (c >= 'a' && c <= 'z') || (c >= '0' && c <= '9');
}

char to_lower(char c) {
    if (c >= 'A' && c <= 'Z') {
        return c + ('a' - 'A');
    }
    return c;
}

bool isPalindrome(char* s) {
    int start = 0 ; 
    int end = 0 ; 

    while (s[end] != '\0') {
        end++ ; 
    } 

    while(start <= end) {
        if(!isAlnum(s[start])) {start++; continue ;}
        if(!isAlnum(s[end])) {end--; continue ;}

        if( tolower(s[start]) != tolower(s[end])) {return false;}
        else {start++; end--;}
    
    }
    return true;
}

