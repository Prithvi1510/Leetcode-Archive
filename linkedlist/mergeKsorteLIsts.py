from typing import List, Optional 

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


##Brute Force 
class SolutionBrute:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode] : 


        nodes = [] 

        for lst in lists: 
            while lst: 
                nodes.append(lst)
                lst = lst.next
        
        nodes.sort(key=lambda node: node.val)

        res = ListNode(0) 
        cur = res 

        for node in nodes: 
            cur.next = ListNode(node.val)
            cur = cur.next 

        return res.next  



## Merged List  
from typing import List, Optional

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode] : 

        if not lists:  # Cleaner check for empty or None list
            return None 
        
        while len(lists) > 1 : 
            mergedLists = [] 
            
            for i in range(0, len(lists), 2): 
                l1 = lists[i]
                
                
                l2 = lists[i+1] if (i+1) < len(lists) else None
                
                mergedLists.append(self.mergeList(l1, l2))

            lists = mergedLists 
            
        return lists[0]
                
    
    def mergeList(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]: 
        
        dummy = ListNode() 
        tail = dummy 

        while l1 and l2: 
            if l1.val <= l2.val: 
                tail.next = l1
                
                l1 = l1.next
            
            else: 
                tail.next = l2
                
                
                l2 = l2.next

            tail = tail.next 

        if l1: 
            tail.next = l1 
        elif l2: 
            tail.next = l2 
        
        return dummy.next
            
