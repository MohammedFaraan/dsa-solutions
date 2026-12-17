class Solution:
    def jump(self, nums: List[int]) -> int:
        n = len(nums)
        q = deque([0])

        steps = 0
        visit = {0, }
        while q:
            print(q)
            qLen = len(q)
            
            for _ in range(qLen):
                i = q.popleft()
                if i == n - 1:
                    return steps
                
                for j in range(i + 1, i + nums[i] + 1):
                    if j in visit:
                        continue

                    q.append(j)
                    visit.add(j)
                
            steps += 1
        
        return steps