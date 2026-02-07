a = "{}{}asasss[]"
b = "{[assadadad]}"
c = "asaas{ssdsd)sssc[jkj]"

def valid_brackets(s):
    mapping={"}":"{","]":"[",")":"("}
    stack=[]
    for ch in s:
        if ch in mapping:
            t=stack.pop()
            if mapping[ch]!=t:
                return False
        elif not ch.isalpha():
            stack.append(ch)
        # print(stack)
    return True

print(valid_brackets(a))
print(valid_brackets(b))
print(valid_brackets(c))