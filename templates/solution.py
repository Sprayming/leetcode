"""题解模板

用法：复制到 easy/ 或 medium/ 或 hard/ 下的题目录，改名为 solution.py
"""

from typing import List


class Solution:
    def solve(self, nums: List[int], target: int) -> List[int]:
        """在这里写解法。

        复杂度：时间 O(n)，空间 O(n)
        """
        seen = {}
        for i, n in enumerate(nums):
            if target - n in seen:
                return [seen[target - n], i]
            seen[n] = i
        return []


if __name__ == "__main__":
    s = Solution()
    assert s.solve([2, 7, 11, 15], 9) == [0, 1]
    assert s.solve([3, 2, 4], 6) == [1, 2]
    print("ok")
