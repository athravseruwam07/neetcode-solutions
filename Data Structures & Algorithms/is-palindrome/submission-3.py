class Solution:
    def isPalindrome(self, s: str) -> bool:
        string = "".join(filter(str.isalnum, s.replace(" ", "").lower()))
        stringList = list(string)
        print(stringList)
        copyString = stringList[:]
        copyString.reverse()
        print(copyString)
        if stringList == copyString:
            return True
        return False
