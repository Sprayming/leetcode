"""LC3 无重复字符的最长子串（中等）

题目：给定一个字符串 s，找出其中不含重复字符的最长子串的长度。

示例：
  "abcabcbb" -> 3   （"abc"）
  "bbbbb"    -> 1   （"b"）
  "pwwkew"   -> 3   （"wke"）
  ""         -> 0
  "dvdf"     -> 3   （"vdf"，注意不是 "dv"）

要改的只有 Solution.solve 里面那几行，下面的测试用例不要动。
"""


class Solution:
    def solve(self, s: str) -> int:
        """返回 s 中不含重复字符的最长子串长度。"""
        seen = set()
        left = 0
        best = 0
        for right in range(len(s)):
            while s[right] in seen:
                seen.remove(s[left])
                left += 1
            seen.add(s[right])
            best = max(best, right - left + 1)
        return best


if __name__ == "__main__":
    s = Solution()
    assert s.solve("abcabcbb") == 3
    assert s.solve("bbbbb") == 1
    assert s.solve("pwwkew") == 3
    assert s.solve("") == 0
    assert s.solve(" ") == 1
    assert s.solve("dvdf") == 3
    print("ok")
