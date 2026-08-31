from typing import Optional


class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None

def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
    slow, fast = head
    while fast and fast.next:
        slow, fast = slow.next, fast.next.next
        if slow == fast:
            break
    else:
        return None
    curr = head
    while curr != slow:
        curr, slow = curr.next, slow.next
    return curr