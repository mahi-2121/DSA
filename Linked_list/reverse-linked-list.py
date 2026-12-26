class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        previous=None
        current=head
        next_node=None
        while current is not None:
            next_node=current.next
            current.next=previous
            previous=current
            current=next_node
        return previous
        
