# Approach: Modified Binary Search
# Time Complexity: O(log n)
# Space Complexity: O(1)
#
# n = length of nums
#
# The array was originally sorted in ascending order
# and then rotated at an unknown pivot.
# All elements are unique.
#
# Use Binary Search to locate the target.
# At least one half of the current search range is sorted.
#
# First, determine which half is sorted.
# Then, check whether the target lies within that sorted half.
# Eliminate the half that cannot contain the target.
#
# Continue until the target is found or the search range is empty.

class Solution:
    def search(self, nums: List[int], target: int) -> int:

        # Initialize the search boundaries.
        left = 0
        right = len(nums) - 1

        # Continue searching while the range is valid.
        while left <= right:

            # Calculate the middle index.
            mid = (left + right) // 2

            # Return the index if the target is found.
            if nums[mid] == target:
                return mid

            # Case 1: The left half is sorted.
            if nums[left] <= nums[mid]:

                # Check if the target lies within the sorted left half.
                if nums[left] <= target < nums[mid]:

                    # Search the left half.
                    right = mid - 1

                else:

                    # The target must be in the right half,
                    # if it exists.
                    left = mid + 1

            # Case 2: The right half is sorted.
            else:

                # Check if the target lies within the sorted right half.
                if nums[mid] < target <= nums[right]:

                    # Search the right half.
                    left = mid + 1

                else:

                    # The target must be in the left half,
                    # if it exists.
                    right = mid - 1

        # Return -1 if the target does not exist.
        return -1