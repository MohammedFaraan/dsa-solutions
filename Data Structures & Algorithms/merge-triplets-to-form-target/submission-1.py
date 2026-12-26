class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        def isTripletValid(triplet):
            for i in range(3):
                if triplet[i] > target[i]:
                    return False
            
            return True
        
        match = defaultdict(bool)

        for i in range(len(triplets)):
            triplet = triplets[i]
            if not isTripletValid(triplet):
                continue
            
            for j in range(3):
                if match[f"{target[j]}_{j}"]:
                    continue
                if triplet[j] == target[j]:
                    match[f"{target[j]}_{j}"] = True

        return len(match) == len(target) and all(match.values())