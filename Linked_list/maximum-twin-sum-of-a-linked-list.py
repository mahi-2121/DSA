class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def pairSum(self, head: ListNode | None) -> int:
        slow=head
        fast=head
        while fast is not None and fast.next is not None:
            slow=slow.next
            fast=fast.next.next
        first_half=head
        second_half=slow
        previous=None
        current=slow
        next_node=None
        while current is not None:
            next_node=current.next
            current.next=previous
            previous=current
            current=next_node
        left=head
        right=previous
        max_sum=0
        while right is not None:
            twin_sum= left.val +right.val
            left=left.next
            right=right.next
            max_sum=max(max_sum,twin_sum)
        return max_sum
        
