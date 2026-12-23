"""1. 两数之和
给定一个整数数组`nums` 和一个整数目标值`target` ，请你在该数组中找出和为目标值`target` 的那两个整数，并返回它们的数组下标。"""

# def two_sum(nums: list, target: int) :
#     for i in range(len(nums)):
#       for j in range(i+1,len(nums)):
#           if nums[i]+nums[j]==target:
#               return [i,j]
              
def two_sum(nums: list, target: int) -> list:
    seen = {}                        # 键：见过的数值；值：它当时的编号
    for i, v in enumerate(nums):     # i 是编号，v 是这个格子的值
        need = target - v            # 我还差多少才能凑成 target
        if need in seen:             # 这个差值以前见过 → 找到了
            return [seen[need], i]
        seen[v] = i                  # 没见过，把当前数记进本子
    return []                        # 题目保证有解，这行只是兜底

result=two_sum([2,7,11,15], 9)
print(result)