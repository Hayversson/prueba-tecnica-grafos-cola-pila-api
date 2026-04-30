def isBalanced(string):
    stack = []
    pairs = {
        ')': '(',
        ']': '[',
        '}': '{' 
    }

    for char in string:
        if char in "([{":
            stack.append(char)
        elif char in ")]}":
            # Si la pila está vacía o el último elemento no coincide con el par esperado retorna False
            if not stack or stack[-1] != pairs[char]:
                return False
            stack.pop()

    return len(stack) == 0

# Prueba
print(isBalanced("([]){}"))  # True
print(isBalanced(")("))  # False
print(isBalanced("([)]"))    # False
print(isBalanced("((("))     # False
print(isBalanced(""))        # True