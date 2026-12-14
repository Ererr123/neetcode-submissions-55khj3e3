# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        count = 0
        ## get total nodes
        curr = head
        while curr:
            count += 1
            curr = curr.next

        ## if head
        if n == count:
            return head.next
        
        ## Get to the right target
        curr = head
        for _ in range(count - n - 1):
            curr = curr.next

        ## Skip node and return
        curr.next = curr.next.next
        return head