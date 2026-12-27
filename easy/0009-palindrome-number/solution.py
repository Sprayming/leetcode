"""LC9 回文数（简单）

题目：给定一个整数 x，如果 x 是回文整数返回 True，否则返回 False。
回文数指正序和倒序读都一样的整数，例如 121、12321。

示例：
  121   -> True
  -121  -> False   （倒过来变成 121-，负号位置对不上）
  10    -> False   （倒过来是 01 = 1）
  0     -> True
  1221  -> True

要改的只有 Solution.solve 里面那几行，下面的测试用例不要动。
"""


class Solution:
    def solve(self, x: int) -> bool:
        if x < 0:
            return False    
        if x != 0 and x % 10 == 0:
            return False    
        reverted = 0
        while x > reverted:
            reverted = reverted * 10 + x % 10
            x= x // 10
        return x== reverted or x == reverted // 10




if __name__ == "__main__":
    s = Solution()
    assert s.solve(121) is True
    assert s.solve(-121) is False
    assert s.solve(10) is False
    assert s.solve(0) is True
    assert s.solve(1221) is True
    assert s.solve(123) is False
    assert s.solve(1000021) is False
    print("ok")
