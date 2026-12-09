"""Apply hash table + heap: Top K Frequent Elements.

Return the k most frequent values (any order). Count with a dict, then
keep a min-heap of size k using your own MinHeap (or heapq on the second
pass, once you've built yours). Target: O(n log k).

Why it matters: "top-k" is the core of search ranking, recommendations,
nearest-neighbour retrieval in RAG systems, and top-k sampling in LLMs.
"""


def top_k_frequent(nums: list[int], k: int) -> list[int]:
    raise NotImplementedError
