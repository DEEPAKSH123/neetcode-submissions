class Solution:
    def nextPermutation(self, nums: List[int]) -> None:
        pivot = -1

        def reverse(l, r):
            while l < r:
                nums[l], nums[r] = nums[r], nums[l]
                l += 1
                r -= 1

        # 1. Find the first decreasing element from the right
        for i in range(len(nums) - 2, -1, -1):
            if nums[i] < nums[i + 1]:
                pivot = i
                break

        # 2. Only swap if a valid pivot was found
        if pivot != -1:
            for i in range(len(nums) - 1, pivot, -1):
                if nums[i] > nums[pivot]:
                    nums[i], nums[pivot] = nums[pivot], nums[i]
                    break

        # 3. Reverse the suffix (reverses the whole array if pivot == -1)
        reverse(pivot + 1, len(nums) - 1)
