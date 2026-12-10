class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sorted1 = list(s)
        sorted1.sort()
        sorted2 = list(t)
        sorted2.sort()

        if sorted1 == sorted2:
            return True
        return False