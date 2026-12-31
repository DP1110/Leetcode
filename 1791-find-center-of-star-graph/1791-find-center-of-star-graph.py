class Solution:
    def findCenter(self, edges):
        a, b = edges[0]
        if a == edges[1][0] or a == edges[1][1]:
            return a
        return b