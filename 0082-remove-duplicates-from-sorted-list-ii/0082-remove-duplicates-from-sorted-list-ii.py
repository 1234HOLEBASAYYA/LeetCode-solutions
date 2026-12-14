# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        dummy=ListNode(0)
        dummy.next=head
        pre=dummy
        curr=head
        while curr:
            if  curr.next!=None and curr.val ==curr.next.val:
                duplicate=curr.val
                curr=curr.next.next
                while curr and curr.val==duplicate:
                    curr=curr.next
                pre.next=curr
            else:
                pre.next=curr
                curr=curr.next
                pre=pre.next
        return dummy.next
        