#include <stdlib.h>

struct ListNode {
      int val;
      struct ListNode* next;
};


struct ListNode* removeNthFromEnd(struct ListNode* head, int n) {
    struct ListNode* curr = head ; 
    struct ListNode* fast = head ; 

    while(fast->next != NULL)
    { 
        n--;
        fast = fast->next;
    }

    if(fast == NULL) 
    { 
        return head->next;
    }

    while(fast->next != NULL)
    { 
        curr = curr->next; 
        fast = fast->next; 

    }

    struct ListNode * temp = curr->next; 
    curr->next = curr->next->next;
    free(temp);
    return head->next; 

}

