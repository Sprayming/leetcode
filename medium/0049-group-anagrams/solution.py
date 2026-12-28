"""LC49 字母异位词分组

复杂度：设字符串数量为 n，最长字符串长度为 k，
时间 O(n * k log k)，空间 O(n * k)。
"""

from collections import defaultdict
from typing import List


class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = defaultdict(list)

        for text in strs:
            # 字母异位词排序后得到相同的键，原字符串仍完整保留在分组中。
            key = "".join(sorted(text))
            groups[key].append(text)

        return list(groups.values())


def normalize(groups: List[List[str]]) -> List[List[str]]:
    """消除分组内顺序和分组间顺序，便于断言比较。"""
    return sorted(sorted(group) for group in groups)


if __name__ == "__main__":
    s = Solution()
    assert normalize(s.groupAnagrams(["eat", "tea", "tan", "ate", "nat", "bat"])) == normalize(
        [["ate", "eat", "tea"], ["nat", "tan"], ["bat"]]
    )
    assert s.groupAnagrams([""]) == [[""]]
    assert s.groupAnagrams(["a"]) == [["a"]]
    assert s.groupAnagrams([]) == []
    print("ok")
