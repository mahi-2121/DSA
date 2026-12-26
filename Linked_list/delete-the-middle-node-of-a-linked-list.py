class Solution:
    def deleteMiddle(self, head: ListNode | None) -> ListNode | None:
        previous=None
        slow=head
        fast=head
        while fast is not None and fast.next is not None:
            previous=slow
            slow=slow.next
            fast=fast.next.next
        if head.next is None:
            return None
        previous.next=slow.next
        return head
