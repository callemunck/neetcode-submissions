class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        if not nums or k <= 0: return []
        res = []
        frq = {}
        for n in nums:
            frq[n] = frq.get(n, 0) + 1
        for _ in range(k):
            best_num, best_count = None, 0
            for k, v in frq.items():
               if best_count < v:
                    best_num = k
                    best_count = v
            res.append(best_num)
            frq.pop(best_num, None)
        return res