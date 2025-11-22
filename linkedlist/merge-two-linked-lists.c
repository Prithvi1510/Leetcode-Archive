#include <stdlib.h>

struct ListNode {
    int val;
    struct ListNode* next;
};

struct ListNode* mergeTwoLists(struct ListNode* list1, struct ListNode* list2) {
    struct ListNode* head = NULL; 
    struct ListNode* tail = NULL; 
    while(list1 != NULL || list2 != NULL){ 
        struct ListNode* newNode = (struct ListNode*)malloc(sizeof(struct ListNode)); 
        newNode->next = NULL; 
        if(list1 == NULL){ newNode->val = list2->val; list2 = list2->next; }
        else if(list2 == NULL){ newNode->val = list1->val; list1 = list1->next ;}
        else{
            if(list1->val < list2->val){ 
                newNode->val = list1->val;
                list1 = list1->next;
            }
            else{
                newNode->val = list2->val;
                list2 = list2->next;
            }
        }

        if(head == NULL){
            head = newNode;
            tail = newNode;
        }
        else{ 
            tail->next = newNode;
            tail = newNode;
        }
    }
    return head;
}

