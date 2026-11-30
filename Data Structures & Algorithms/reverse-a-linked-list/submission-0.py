# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
# Linked List
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None
        cur = head

        while cur:
            nxt = cur.next    # 1. 先存下一个
            cur.next = prev   # 2. 反转指针
            prev = cur        # 3. prev 前移
            cur = nxt         # 4. cur 前移

        return prev           # cur 走到 None 时，prev 是新的头