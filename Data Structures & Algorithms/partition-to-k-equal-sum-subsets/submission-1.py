class Solution:
    def canPartitionKSubsets(self, nums: List[int], k: int) -> bool:
        if sum(nums) % k != 0:
            return False

        nums.sort(reverse=True)
        target = sum(nums) // k
        used = [False] * len(nums)

#--------------------------------------------------------------------
# Start backtracking and if k = 0 means we found all the pairs and we will return true immediately
# Now if we got subset sum = target then we will satrt new backtracking from 0

        def backtrack(i, k, subsetSum):
            if k == 0:
                return True
            if subsetSum == target:
                return backtrack(0, k - 1, 0)

#--------------------------------------------------------------------
# Try each unused number that fits in the current subset.
# Mark it as used and continue from the next index.
# If this choice helps finish all the subsets, return True.
# If it leads to a dead end, mark it as unused and try another number. 
            for j in range(i, len(nums)):
                if used[j] or subsetSum + nums[j] > target:
                    continue
                used[j] = True
                if backtrack(j + 1, k, subsetSum + nums[j]):
                    return True
#--------------------------------------------------------------------
                used[j] = False
            return False

        return backtrack(0, k, 0)