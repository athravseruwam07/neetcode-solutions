class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        stringList = list(s)
        pairs = {
            '{': '}',
            '[': ']',
            '(': ')'
        }

        for char in s:
            if char in pairs:
                stack.append(pairs[char])
            else:
                if len(stack) == 0:
                    return False
                else:
                    if char != stack[-1]:
                        return False
                    else:
                        stack.pop()
        return len(stack) == 0
        

                
            

        