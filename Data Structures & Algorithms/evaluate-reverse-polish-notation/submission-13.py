class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operators = {"+", "-", "*", "/"}
        stack = []
        res = 0
        
        for token in tokens:
            if token not in operators:
                stack.append(int(token))
            else:
                if token == "+":
                    stack.append(stack.pop() + stack.pop())                    
                elif token == "-":
                    temp = stack.pop()
                    stack.append(stack.pop() - temp)
                elif token == "*":
                    stack.append(stack.pop() * stack.pop())
                else:
                    temp = stack.pop()
                    stack.append(int(stack.pop() / temp))
            #print(stack)
        return stack[-1]

