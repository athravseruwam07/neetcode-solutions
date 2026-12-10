class Solution:
    def isPalindrome(self, s: str) -> bool:
        string = "".join(filter(str.isalnum, s.replace(" ", "").lower()))
        reversedString = string[::-1]
        return reversedString == string
