"""Warm-up: reverse a list in place using two pointers.

Rules: no slicing (nums[::-1]), no reversed(), no list.reverse().
Target: O(n) time, O(1) extra space.
"""


def reverse_in_place(nums: list[int]) -> None:

    left  = 0
    right = len(nums) - 1
    
    

   
    while left < right:

        nums[left], nums[right] = nums[right], nums[left]

        left += 1
        right -= 1
        
       

if __name__ == "__main___":
    assert reverse_in_place([1,2,3,4,5,6])
    assert reverse_in_place([9,8,7,6,5])

