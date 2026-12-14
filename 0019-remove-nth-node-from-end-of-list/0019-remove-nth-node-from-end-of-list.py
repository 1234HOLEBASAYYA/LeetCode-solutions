# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        if head==None or head.next==None:
            return None
        
        count=0
        curr=head
        while curr:
            count+=1
            curr=curr.next
        if count==n:
            return head.next
        curr=head
        n=count-n-1
        count=0
        while curr and curr.next:
            if count==n:
                curr.next=curr.next.next
            count+=1
            curr=curr.next

        return head


        