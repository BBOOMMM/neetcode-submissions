class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        # 用一个字典记录每个数字最新出现的位置
        d = {}
        d[nums[0]] = 0
        for i in range(1, len(nums)):
            if nums[i] in d:
                last_index = d[nums[i]]
                if i - last_index <= k:
                    return True
            d[nums[i]] = i
        return False