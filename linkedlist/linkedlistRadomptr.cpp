#include <stdio.h> 
#include <unordered_map>

class Node {
public:
    int val;
    Node* next;
    Node* random;
    
    Node(int _val) {
        val = _val;
        next = NULL;
        random = NULL;
    }
};

// ////////////////////2 PASS METHOD //////////////////////////////

// class Solution { 
//     public: 
//         Node* copyRandomList(Node* head) { 
//             std::unordered_map<Node* , Node*> oldToCopy ; 

//             Node* curr = head ; 

//             //Pass 1 
//             while (curr != NULL){ 
//                 oldToCopy[curr] = new Node(curr->val) ;
//                 curr = curr->next ; 
//             }
            
//             curr = head  ;
//             while( curr != NULL) { 
//                 Node* currNode = oldToCopy[curr] ; 

//                 currNode->next = oldToCopy[curr->next] ; 
                
//                 currNode->random = oldToCopy[curr->random ] ; 
//                 currNode = currNode->next ; 

//             }

//             return  oldToCopy[head] ; 
//         }
//     }; 


// Space 1 soultion 
class Solution { 
    public: 
    Node* copyRandomList(Node* head) { 
        
    } 


}