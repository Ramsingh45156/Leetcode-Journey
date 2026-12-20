class Solution:
    def subArrayRanges(self, nums: List[int]) -> int:
        ans = cur = 0  # cur: the sum of ranges of all subarrays that end here
        highs, lows = [], []  # (value, how many starts have it as their max / min)
        for x in nums:
            cnt = 1
            while highs and highs[-1][0] <= x:
                v, c = highs.pop()
                cur += (x - v) * c  # for these starts the max grows from v to x
                cnt += c
            highs.append((x, cnt))

            cnt = 1
            while lows and lows[-1][0] >= x:
                v, c = lows.pop()
                cur += (v - x) * c  # for these starts the min drops from v to x
                cnt += c
            lows.append((x, cnt))

            ans += cur

        return ans