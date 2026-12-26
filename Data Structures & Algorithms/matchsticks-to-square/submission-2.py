class Solution:
    def makesquare(self, matchsticks: List[int]) -> bool:
        length = sum(matchsticks) // 4
        sides = [0] * 4

        matchsticks.sort(reverse=True)

        if sum(matchsticks) / 4 != length:
            return False

        def backtrack(i):
            if i == len(matchsticks):
                return True
            
            for j in range(4): # Bcoz we have 4 sides to cover
                if sides[j] + matchsticks[i] <= length:
                    sides[j] += matchsticks[i] # so this is for let say 1-1 = 1+ 1 = 2 to fill in one side

                    if backtrack(i+1):
                        return True
                    sides[j] -= matchsticks[i]
            return False
        return backtrack(0)
