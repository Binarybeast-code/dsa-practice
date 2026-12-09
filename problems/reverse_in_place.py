"""Warm-up: reverse a list in place using two pointers.

Rules: no slicing (nums[::-1]), no reversed(), no list.reverse().
Target: O(n) time, O(1) extra space.
"""


def reverse_in_place(nums: list[int]) -> None:


    right = len(nums) - 1
    left  = 0
    

   
    while right > left:

        nums[left], nums[right] = nums[right], nums[left]

        right -= 1
        left += 1
       

if __name__ == "__main___":
    assert reverse_in_place([1,2,3,4,5,6])
    assert reverse_in_place([9,8,7,6,5])

