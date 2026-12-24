from collections import Counter

class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        groups = len(hand) / groupSize

        if not groups.is_integer():
            return False
        
        freq = Counter(hand)
        nums = sorted(freq)
        
        for _ in range(int(groups)):
            group = []
            for num in nums:
                if freq[num] == 0:
                    continue
                
                if group and num != group[-1] + 1:
                    return False
                
                group.append(num)
                freq[num] -= 1

                if len(group) == groupSize:
                    break
            
            if len(group) != groupSize:
                return False
        
        return True