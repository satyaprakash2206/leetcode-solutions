class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        hashmap={}
        for i in range(len(nums)):
            d = target-nums[i]
            if d in hashmap:
                return [i,hashmap[d]]
            hashmap[nums[i]]=i