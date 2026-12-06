class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:

        val = {}

        for num in nums:
            if num in val:
                return True
            else:
                val[num] = 1

        return False