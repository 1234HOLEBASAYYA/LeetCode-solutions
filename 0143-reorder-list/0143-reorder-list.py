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
        s=slow.next
        slow.next=None
        pre=None
        while s:
            nex=s.next
            s.next=pre
            pre=s
            s=nex
        s=pre
        f=head
        
        while s:
            nex1=f.next
            nex2=s.next

            f.next=s
            s.next=nex1

            f=nex1
            s=nex2
            
            



        