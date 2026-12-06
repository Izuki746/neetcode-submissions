from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = Counter(nums).most_common(k)
        ret = []
        for i in range(len(counts)):
            ret.append(counts[i][0])
        return ret


        