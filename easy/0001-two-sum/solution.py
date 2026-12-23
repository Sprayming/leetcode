"""LC1 两数之和（简单）

题目：给定整数数组 nums 和整数目标值 target，在该数组中找出和为 target 的两个整数，
返回它们的数组下标。每个输入只会对应一个答案，同一个元素不能重复使用，返回顺序不限。

示例：
  nums = [2, 7, 11, 15], target = 9  ->  [0, 1]
  nums = [3, 2, 4],      target = 6  ->  [1, 2]
  nums = [3, 3],         target = 6  ->  [0, 1]
"""

from typing import List


class Solution:
    def solve(self, nums: List[int], target: int) -> List[int]:
        # 边遍历边把「已经见过的值 -> 下标」写进哈希表：
        # 对当前值 v 来说，只要 target - v 出现过，就找到了答案。
        seen: dict[int, int] = {}
        for i, v in enumerate(nums):
            need = target - v
            if need in seen:
                return [seen[need], i]
            seen[v] = i
        return []  # 题目保证有解，这里只是兜底


if __name__ == "__main__":
    s = Solution()
    assert s.solve([2, 7, 11, 15], 9) == [0, 1]
    assert s.solve([3, 2, 4], 6) == [1, 2]
    assert s.solve([3, 3], 6) == [0, 1]
    assert s.solve([-3, 4, 3, 90], 0) == [0, 2]
    print("ok")
