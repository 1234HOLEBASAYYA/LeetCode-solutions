# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def swapPairs(self, head: ListNode | None) -> ListNode | None:
        dummy=ListNode(0)
        dummy.next=head
        pre=dummy
        curr=head

        while pre.next and pre.next.next:
            f=curr
            s=curr.next

            f.next=s.next
            s.next=f
            pre.next=s
            curr=f.next
            pre=f
        return dummy.next


        