
from typing import Optional
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random

# class Solution:
#     def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        
#         if(head == None): 
#             return head 
        
#         oldToCopy = {None : None } 

#         # First Pass 
#         cur = head 
#         while cur != None: 
#             oldToCopy[cur] = Node(x = cur.val)
#             cur = cur.next 
        
#         cur = head # Definition for a Node.


#         while cur != None: 
#             curNode = oldToCopy[cur]

#             #Next Pointer 
#             curNode.next = oldToCopy[cur.next]

#             #Random Pointer 
#             curNode.random =  oldToCopy[cur.random]

#             cur = cur.next 
    
        
#         return oldToCopy[head]
    


class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        pass 
    


##sP