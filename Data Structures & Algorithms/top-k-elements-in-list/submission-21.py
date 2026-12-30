class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        if not nums or k <= 0: return []
        res = []
        frq = {}
        for n in nums:
            frq[n] = frq.get(n, 0) + 1
        for _ in range(k):
            bigest = max(frq, key=frq.get)
            res.append(bigest)
            frq.pop(bigest)
        return res