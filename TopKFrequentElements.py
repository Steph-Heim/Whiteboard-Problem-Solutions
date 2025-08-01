class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqmap=defaultdict(int)
        for i in nums:
            freqmap[i] += 1

        listoffreq=[[] for z in range((len(nums))+1) ]

        for j, freq in freqmap.items():
            listoffreq[freq].append((j))
        result=[]
        for i in range(len(nums), 0,-1):
            if not listoffreq[i]:
                continue
            for num in listoffreq[i]:
                result.append(num)
                if len(result) == k:
                    return result
        return result