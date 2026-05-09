class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}

        # Step 1: Count how many times each number appears
        for n in nums:
            count[n] = 1 + count.get(n, 0)

        # Step 2: Make a list of lists (buckets) for frequencies
        freq = [[] for i in range(len(nums) + 1)]

        # Step 3: Put each number inside the "bucket" of its frequency
        for n, c in count.items():
            freq[c].append(n)

        # Step 4: Pick the top k frequent numbers from the buckets
        res = []
        for i in range(len(freq) - 1, 0, -1):  # go backwards
            for n in freq[i]:
                res.append(n)
                if len(res) == k:
                    return res
