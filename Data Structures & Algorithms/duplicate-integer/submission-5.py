class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        if not nums: return False
        seen = set()
        for i, x in enumerate(nums, start=1):
            seen.add(x)
        if len(seen) != i:
            return True
        return False 
