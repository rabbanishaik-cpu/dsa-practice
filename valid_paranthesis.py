def is_valid(s):
    # Use a stack to track opening brackets as we move through the string.
    # When we see a closing bracket, check if it matches the last opening bracket.
    # If there is a mismatch or the stack is empty, the string is invalid.
    # At the end, the stack must be empty for the string to be valid.
    stack = []
    pairs = {
        ')': '(',
        '}': '{',
        ']': '['
    }

    for char in s:
        # If it's an opening bracket, push it onto the stack.
        if char in "({[":
            stack.append(char)
        # If it's a closing bracket, it must match the top of the stack.
        elif char in ")}]":
            if stack and stack[-1] == pairs[char]:
                stack.pop()
            else:
                return False

    # All opening brackets must be closed, so the stack should be empty.
    return len(stack) == 0

print(is_valid("()["))
