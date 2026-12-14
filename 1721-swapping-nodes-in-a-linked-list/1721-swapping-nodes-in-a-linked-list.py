# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def swapNodes(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        count=0
        n=k
        curr2=head
        while curr2:
            count+=1
            curr2=curr2.next
        # for i in range(k):
        curr=head
        k=k-1
        while k!=0:
            k=k-1
            curr=curr.next
            
        curr.val
        curr1=head
        k=count-n
        for i in range(k):
            curr1=curr1.next
        curr1.val,curr.val=curr.val,curr1.val
        return head
        




            


        