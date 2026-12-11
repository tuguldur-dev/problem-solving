class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result = []
        def dfs(i: int, subset: List[int]):
            if i == len(nums):
                result.append(subset.copy())
                return
            dfs(i+1, subset)
            dfs(i+1, subset+[nums[i]])

        dfs(0, [])
            
        return result
            
        