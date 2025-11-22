#include <stdio.h>
#include <string.h>

int characterReplacement(char* s, int k) {
    int count[26] = {0};  
    int left = 0, res = 0, maxCount = 0;
    
    for (int right = 0; s[right] != '\0'; right++) {
        // Increment count of current character
        count[s[right] - 'A']++;
        
        
        maxCount = 0;
        for (int i = 0; i < 26; i++) {
            if (count[i] > maxCount) {
                maxCount = count[i];
            }
        }
        
        while ((right - left + 1) - maxCount > k) {
            count[s[left] - 'A']--;  
            left++;  
        }
        
        if (right - left + 1 > res) {
            res = right - left + 1;
        }
    }
    
    return res;
}

int main() {
    char s[] = "AABABBA";
    int k = 1;
    int result = characterReplacement(s, k);
    printf("The length of the longest substring is: %d\n", result);
    return 0;
}
