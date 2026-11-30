class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        operators = ['+','-','*','/']
        s = []
        for t in tokens:
            if t not in operators: # number
                s.append(int(t))
            else: # operator
                numr = s.pop()
                numl = s.pop()
                if t == '+':
                    r = numl + numr
                    s.append(r)
                elif t == '-':
                    r = numl - numr
                    s.append(r)
                elif t == '*':
                    r = numl * numr
                    s.append(r)
                elif t == '/':
                    r = int(numl / numr)
                    s.append(r)
        return s.pop()


        