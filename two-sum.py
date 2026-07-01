class Solution:
    def twoSum(self, nums, target):
        seen={}
        for i in range(len(nums)):
            current=nums[i]
            needed=target-current
            if needed in seen:
                return [seen[needed],i]
            seen[current]=i
        return []

solution = Solution()
print(solution.twoSum([1,2,4,5], 9))

# Create an empty dictionary seen.
# Loop through the array with index i and value current = nums[i].
# Compute needed = target - current.
# If needed is already in seen, then:
# return [seen[needed], i]
# Otherwise, store seen[current] = i.
# If the loop finishes without finding a pair, return [].
        
        