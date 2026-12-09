"""Warm-up: Two Sum.

Return indices [i, j] with i < j such that nums[i] + nums[j] == target.
Exactly one answer exists. Target: O(n) time using a dict.
(First write the O(n^2) version, then ask: "what am I searching for
repeatedly, and how can I make that search O(1)?")
"""


def two_sum(nums: list[int], target: int) -> list[int] | None:

    seen = {}

    for i in range(len(nums)):
        compliment = target - nums[i]

        if compliment in seen:
            return [seen[compliment], i]

        seen[nums[i]] = i

    return None


if __name__ == "__main__":
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    assert two_sum([3, 3], 6) == [0, 1]
    assert two_sum([1, 2, 3, 4], 5) == [1, 2]
    print("all checks passed")
