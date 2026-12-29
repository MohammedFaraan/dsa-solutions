
class Solution:
    def checkValidString(self, s: str) -> bool:
        openStack = []
        starStack = []

        for i, c in enumerate(s):
            if c == "(":
                openStack.append(i)

            elif c == "*":
                starStack.append(i)

            else:
                if openStack:
                    openStack.pop()
                elif starStack:
                    starStack.pop()
                else:
                    return False

        while openStack and starStack:
            if openStack[-1] < starStack[-1]:
                openStack.pop()
                starStack.pop()
            else:
                return False

        return len(openStack) == 0