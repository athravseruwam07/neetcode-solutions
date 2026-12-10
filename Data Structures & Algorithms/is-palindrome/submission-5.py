class Solution:
    def isPalindrome(self, s: str) -> bool:
        string = "".join(filter(str.isalnum, s.replace(" ", "").lower()))
        reversedString = string[::-1]
        if reversedString == string:
            return True
        return False
