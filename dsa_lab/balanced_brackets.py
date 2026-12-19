"""Use a stack to validate matching bracket pairs."""

def balanced(text):
    close = {")": "(", "]": "[", "}": "{"}
    stack = []
    for char in text:
        if char in close.values():
            stack.append(char)
        elif char in close:
            if not stack or stack.pop() != close[char]:
                return False
        else:
            return False
    return not stack


def test():
    assert balanced("([]{})")
    assert not balanced("([)]")
    assert balanced("")


if __name__ == "__main__":
    test()
