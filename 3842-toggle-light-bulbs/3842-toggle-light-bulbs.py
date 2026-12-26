class Solution(object):
    def toggleLightBulbs(self, bulbs):
        state = {}
        for i in bulbs:
            if i in state:
                state[i] +=1 
            else:
                state[i] = 1
        ans = []
        for key in state:
            if state[key] %2 != 0:
                ans.append(key)
        ans.sort()
        return [] if len(ans) < 1 else ans 