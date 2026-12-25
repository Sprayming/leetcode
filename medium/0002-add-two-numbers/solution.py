"""LC2 两数相加（中等）

题目：给定两个非空链表，分别表示两个非负整数，数字按**逆序**存储，每个节点只存一位数字。
把这两个数相加，返回同样用逆序链表表示的结果。除了数字 0 本身，不会有前导零。

示例：
  l1 = [2, 4, 3] 表示 342，l2 = [5, 6, 4] 表示 465  ->  [7, 0, 8] 表示 807
  l1 = [0], l2 = [0]                              ->  [0]
  l1 = [9, 9, 9, 9, 9, 9, 9], l2 = [9, 9, 9, 9]   ->  [8, 9, 9, 9, 0, 0, 0, 1]

要改的只有 Solution.solve 里面那几行，ListNode 和下面的测试用例不要动。
"""

from typing import List, Optional



class ListNode:
    def __init__(self, val: int = 0, next: "Optional[ListNode]" = None):
        self.val = val
        self.next = next


def build_list(values: List[int]) -> Optional[ListNode]:
    """把 [2, 4, 3] 变成 2 -> 4 -> 3 的链表，方便写用例。"""
    head = None
    for v in reversed(values):
        head = ListNode(v, head)
    return head


def to_list(head: Optional[ListNode]) -> List[int]:
    """把链表还原成数组，方便断言。"""
    out = []
    while head:
        out.append(head.val)
        head = head.next
    return out


class Solution:
    def solve(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0)
        tail = dummy
        carry = 0                                # 新增：进位，一开始是 0
        while l1 is not None and l2 is not None:
            total = l1.val + l2.val + carry      # 改动：加上一位的进位
            carry = total // 10                  # 新增：算出新的进位
            tail.next = ListNode(total % 10)     # 改动：本位只留余数
            tail = tail.next
            l1 = l1.next
            l2 = l2.next
        print(to_list(dummy.next))
        return dummy.next    


if __name__ == "__main__":
    s = Solution()
    assert to_list(s.solve(build_list([2, 4, 3]), build_list([5, 6, 4]))) == [7, 0, 8]
    assert to_list(s.solve(build_list([0]), build_list([0]))) == [0]
    assert to_list(s.solve(build_list([9, 9, 9, 9, 9, 9, 9]), build_list([9, 9, 9, 9]))) == [8, 9, 9, 9, 0, 0, 0, 1]
    assert to_list(s.solve(build_list([5]), build_list([5]))) == [0, 1]
    print("ok")
