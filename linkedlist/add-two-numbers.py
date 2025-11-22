from typing import Optional

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]):

        head = ListNode(val = 0)
        prev = head
        carry = 0 

        while(l1 or l2 or carry): 

            a = 0 if l1 is None else l1.val
            b = 0 if l2 is None else l2.val 

            sum = a + b + carry
            carry = 0 if sum < 9 else 1

            nodeValue = sum%10
            newNode = ListNode(nodeValue) 
            prev.next = newNode
            prev = prev.next

            if l1 != None: l1 = l1.next
            if l2 != None: l2 = l2.next
        
        return head.next



        


            
