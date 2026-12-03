# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        hashSet = set()
        node = head

        while node:
            if node in hashSet:
                return True

            hashSet.add(node)
            node = node.next

        
 
        return False 