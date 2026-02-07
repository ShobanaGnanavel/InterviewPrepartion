def most_repeated(s):
    char_count={}
    for char in s:
        char_count[char]=char_count.get(char,0)+1
    
    max_char=max(char_count,key=char_count.get)

    return max_char

inp='aaaaaaabbbcddeefffff'
# print(most_repeated(inp))

def first_non_repeated(s):
    char_count={}
    for char in s:
        char_count[char]=char_count.get(char,0)+1
    for ch in s:
        if char_count[ch] == 1:
            return ch

print(first_non_repeated("swiss"))