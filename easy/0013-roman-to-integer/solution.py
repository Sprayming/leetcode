"""LC13 罗马数字转整数（简单）

题目：给定一个罗马数字字符串 s，把它转换成整数。

罗马数字由 7 个符号组成：
  I=1  V=5  X=10  L=50  C=100  D=500  M=1000

组合规则（本题只需这两条）：
  1. 通常从左到右按"大数在左"书写，数值直接相加：VI = 5 + 1 = 6
  2. 小数在大数左边表示减法：IV = 5 - 1 = 4，IX = 9，XL = 40，XC = 90，CD = 400，CM = 900

示例：
  "III"       -> 3
  "IV"        -> 4
  "IX"        -> 9
  "LVIII"     -> 58      （L=50, V=5, III=3）
  "MCMXCIV"   -> 1994    （M=1000, CM=900, XC=90, IV=4）

要改的只有 Solution.solve 里面那几行，下面的测试用例不要动。
"""


class Solution:
    def solve(self, s: str) -> int:
        """把罗马数字字符串 s 转成整数。"""
        table = {
            "I": 1, "V": 5, "X": 10, "L": 50,
            "C": 100, "D": 500, "M": 1000,
        }
        total = 0
        for i in range(len(s)):
            cur = table[s[i]]
            if i + 1 < len(s) and cur < table[s[i + 1]]:
                total -= cur
            else:
                total += cur
        return total


if __name__ == "__main__":
    sol = Solution()
    assert sol.solve("III") == 3
    assert sol.solve("IV") == 4
    assert sol.solve("IX") == 9
    assert sol.solve("LVIII") == 58
    assert sol.solve("MCMXCIV") == 1994
    assert sol.solve("I") == 1
    assert sol.solve("MMMCMXCIX") == 3999
    print("ok")
