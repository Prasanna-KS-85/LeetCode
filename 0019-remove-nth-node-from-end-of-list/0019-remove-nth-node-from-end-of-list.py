# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        dummy_node = ListNode(0,head)

        slow = dummy_node
        fast = dummy_node

        for i in range(n):
            fast = fast.next

        while fast.next is not None:
            slow = slow.next 
            fast = fast.next
        
        # slow is now just before the node we want to remove, so skip over that node
        slow.next = slow.next.next

        return dummy_node.next
