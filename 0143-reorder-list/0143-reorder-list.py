# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reorderList(self, head: ListNode | None) -> None:
        """
        Do not return anything, modify head in-place instead.
        """
        fast=head
        slow=head
        while fast and fast.next:
            fast=fast.next.next
            slow=slow.next
        second=slow.next
        slow.next=None
        pre=None
        while second:
            nex=second.next
            second.next=pre
            pre=second
            second=nex
        second=pre
        fast=head
        while second:
            temp1=fast.next
            temp2=second.next

            fast.next=second
            second.next=temp1
            
            fast=temp1
            second=temp2
        

        