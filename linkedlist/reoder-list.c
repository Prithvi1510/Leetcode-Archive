#include <stdlib.h>

struct ListNode {
    int val;
    struct ListNode* next;
};


struct ListNode* findMid(struct ListNode* head)
{
    //struct ListNode* prev = NULL;
    struct ListNode* slow = head;
    struct ListNode* fast = head; 

    while(fast != NULL && fast->next != NULL){ 
        //prev = slow ; 
        slow = slow->next; 
        fast = fast->next->next;  
    }
    //prev = NULL ; 
    return slow ; 
}

struct ListNode* reverseList(struct ListNode* head) { 
    struct ListNode* prev = NULL; 
    struct ListNode* curr = head;  
    while (curr != NULL) {
        struct ListNode* temp = curr->next; 
        curr->next = prev; 
        prev = curr; 
        curr = temp; 
    }
    return prev; 
}

void mergeList(struct ListNode* head, struct ListNode* reversed) { 
    while (head != NULL && reversed != NULL) {
        struct ListNode* headNext = head->next;
        struct ListNode* reversedNext = reversed->next;

        head->next = reversed;
        if (headNext == NULL) {
            break;
        }

        reversed->next = headNext;
        head = headNext;
        reversed = reversedNext;
    }
}

void reorderList(struct ListNode* head) {
    struct ListNode* mid = findMid(head);
    struct ListNode* reversed = reverseList(head);
    mergeList(head, reversed);
}