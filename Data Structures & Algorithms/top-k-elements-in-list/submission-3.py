class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hs = {}
        for num in nums:
            hs[num] = hs.get(num, 0) + 1

        hs_sorted = dict(sorted(hs.items(), key=lambda item: item[1], reverse=True))

        res =[]
        for num, _ in hs_sorted.items():
            if k <= 0:
                break
            res.append(num)
            k -= 1
        return res