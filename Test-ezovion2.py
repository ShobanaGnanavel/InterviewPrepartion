def longest_word(arr):
    # arr=set(arr)
    lst=arr.split()
    # t={}
    # for word in lst:
    #   t[word] = len(word)
    # result = max(t.values())
    # out = [key for key, val in t.items() if val==result]
    out = max(lst,key=len)
    return out
print(longest_word('The fox jumps over the lazy animal'))

def longest_repeating_character(arr):
    s=set()
    longest_str=0
    l=0
    for r in range(len(arr)):

        while arr[r] in s:
           s.pop()
           l+=1
        s.add(arr[r])
        longest_str = max(longest_str,r-l+1)

    return longest_str

# print(longest_repeating_character('abcabcdebb'))

def longest_sequence(nums):
    
    result=[]
    longest=0
    for r in range(len(nums)):
    # for num in nums:
        if nums[r] - 1 not in nums:
            next_num = nums[r]+1
            length=1
            while next_num in nums:
                result.append(next_num)
                next_num +=1
                length+=1
                r+=1
            longest = max(longest,length)
    print(result)
    return longest
         
   


inp=[107,101, 4, 102, 5, 105, 1, 103, 2, 104, 106]
# print(longest_sequence(inp))


def non_repeating_character(arr):
    s= []
    r=[]
    # l=0
    
    for r in range(1,len(arr)):
        # l=r-1
        count=1
        while arr[l] == arr[r]:
            # s.pop()
            count+=1
            l=r
            r+=1
        
        # s.append[arr[l]]
        if count==1:
           r.append(arr[r])
    return s[0]



print(non_repeating_character('aabbbddceef'))
