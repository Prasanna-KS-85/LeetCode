# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:

        dummy_node = ListNode()
        tail_node = dummy_node 
        first_p = list1
        second_p = list2

        while first_p is not None and second_p is not None:
            if first_p.val <= second_p.val:
                tail_node.next = first_p
                first_p = first_p.next

            else:
                tail_node.next = second_p
                second_p = second_p.next

            tail_node = tail_node.next

        if first_p is not None:
            tail_node.next = first_p
        else:
            tail_node.next = second_p

        return dummy_node.next
        