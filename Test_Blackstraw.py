from collections import defaultdict

def longest_recurrent_substring(words):
    substring_map = defaultdict(set)

    for word in words:
        n = len(word)
        for i in range(n):
            for j in range(i + 1, n + 1):
                substring = word[i:j]
                substring_map[substring].add(word)

    # Filter substrings appearing in more than one word
    recurrent = [
        s for s, w in substring_map.items()
        if len(w) > 1
    ]

    # Return the longest recurrent substring
    return max(recurrent, key=len) if recurrent else ""

# Example
keywords = ['milk', 'catalog', 'c+', 'python', 'cat', 'dog', 'cashless', 'encashment']
print(longest_recurrent_substring(keywords))
