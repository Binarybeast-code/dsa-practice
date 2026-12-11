# DSA Practice — Data Structures from Scratch (Python)

Building core data structures from scratch, then **using** each one to solve a
real problem. Goal: real understanding, clean code, and algorithmic thinking,
not memorisation.

## The roadmap (do it in this order)

Each level builds the muscle the next one needs. 🔨 = build a structure,
🧩 = use what you built to solve a problem.

| # | Level | Type | Task | File | Why it's here |
|---|-------|------|------|------|---------------|
| 1 | 1 · Warm-up | 🧩 | Reverse in place | `problems/reverse_in_place.py` | Two pointers, index boundaries |
| 2 | 1 · Warm-up | 🧩 | Two Sum | `problems/two_sum.py` | Brute force → "make the search O(1)" |
| 3 | 1 · Warm-up | 🔨 | Stack | `data_structures/stack.py` | Simplest structure: one invariant |
| 4 | 1 · Warm-up | 🧩 | Valid Parentheses | `problems/valid_parentheses.py` | First time a structure *solves* something |
| 5 | 2 · Linear | 🔨 | Dynamic Array | `data_structures/dynamic_array.py` | Memory, resizing, amortised O(1) |
| 6 | 2 · Linear | 🔨 | Singly Linked List | `data_structures/linked_list.py` | Pointers, dummy-node trick |
| 7 | 2 · Linear | 🧩 | Reverse Linked List | `problems/reverse_linked_list.py` | Pointer juggling, iterative vs recursive |
| 8 | 2 · Linear | 🔨 | Deque | `data_structures/deque.py` | Doubly linked list, sentinels |
| 9 | 3 · Lookup & priority | 🔨 | Hash Table | `data_structures/hash_table.py` | Hashing, collisions, load factor |
| 10 | 3 · Lookup & priority | 🧩 | LRU Cache | `problems/lru_cache.py` | Combine 2 structures (classic interview) |
| 11 | 3 · Lookup & priority | 🔨 | Min-Heap | `data_structures/heap.py` | Array-as-tree, sift up/down |
| 12 | 3 · Lookup & priority | 🧩 | Top K Frequent | `problems/top_k_frequent.py` | Top-k: ranking, RAG retrieval, LLM sampling |
| 13 | 4 · Trees & graphs | 🔨 | Binary Search Tree | `data_structures/bst.py` | Recursion, ordered data, tricky delete |
| 14 | 4 · Trees & graphs | 🔨 | Graph | `data_structures/graph.py` | Adjacency lists, BFS/DFS, visited sets |
| 15 | 4 · Trees & graphs | 🧩 | Number of Islands | `problems/num_islands.py` | Seeing a grid *as* a graph |
| 16 | 4 · Trees & graphs | 🔨 | Union-Find | `data_structures/union_find.py` | Connectivity, path compression |
| 17 | 5 · Advanced | 🔨 | Segment Tree | `data_structures/segment_tree.py` | Divide & conquer on ranges |

## The loop for every task

1. **Read the test file first.** The tests are the spec. Predict what each one checks.
2. **Invariant + sketch** — copy `notes/TEMPLATE.md` to `notes/<name>.md`, write the
   invariant, draw a 3–5 element example, list each operation's idea.
3. **Implement** until `pytest tests/test_<name>.py -v` is green. Don't touch the tests.
4. **Write one test of your own** for an edge case you thought of.
5. **Complexity** — time/space in every method's docstring, and *why*.
6. **Commit** — one commit per task.
7. **Re-solve from a blank file** after 1 day and after 3 days, without looking.

Stuck? 25 minutes of honest effort → read one hint → still stuck → read a solution,
close it, wait an hour, rewrite from scratch. Log the missing insight in your notes.

## Daily rhythm (~10 reps a day)

- New tasks: as many as you can do *properly* (roughly 3–4 on easy days, 1–2 later).
- Re-solves: yesterday's tasks + those from 3 days ago, from a blank file.
- Every re-solve and every new task counts as a rep.

## Run the tests

```bash
pip install pytest
pytest                                 # everything (all red at the start — that's the point)
pytest tests/test_stack.py -v          # one task
```

## Progress

| # | Task | Solved | Re-solve +1d | Re-solve +3d | Key insight |
|---|------|--------|--------------|--------------|-------------|
| 1 | Reverse in place | ✅ 2026-12-09 | ✅ 2026-12-11 | a,b = b, a; tuple swipe makes swipe O(1); track upper and lower index | |
| 2 | Two Sum | ✅ 2026-12-09 | ✅ 2026-12-11| complement = target - num; dict makes lookup O(1); check before store | |
| 3 | Stack | | | first ds implemented from scratch: push(), pop(), peek, size()  | |
| 4 | Valid Parentheses | | | | |
| 5 | Dynamic Array | | | | |
| 6 | Singly Linked List | | | | |
| 7 | Reverse Linked List | | | | |
| 8 | Deque | | | | |
| 9 | Hash Table | | | | |
| 10 | LRU Cache | | | | |
| 11 | Min-Heap | | | | |
| 12 | Top K Frequent | | | | |
| 13 | Binary Search Tree | | | | |
| 14 | Graph | | | | |
| 15 | Number of Islands | | | | |
| 16 | Union-Find | | | | |
| 17 | Segment Tree | | | | |
