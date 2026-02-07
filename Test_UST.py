def reverse(s):
    rev=''
    t=''
    digit=False
    for ch in s:
        if ch.isdigit() :
            rev+=ch
            digit=True
        else:
            if digit:
                # print(rev)
                t=ch+t
                # rev=rev+ch
            else:
                rev=ch+rev
    return rev+t   
    # return ''.join(list(rev))
print(reverse('hello123abc'))



# Input: "aabbc" → Output: "22221"
def char_frequency(word):
    res=''
    for ch in word:
        res+=str(word.count(ch))
    return res
# print(char_frequency('aabbc'))
    
# Return only characters that occur once
# Input: "aabbcd" → Output: "cd"

def unique_char(word):
    res=''
    count=0
    d={}
    
    # i=0
    # for i in range(0,len(word)):
    #     if word[i]==word[i+1]:
    #         count+=1
    #     else: count=1
    for ch in word:
        # if ch not in d:
        #     d[ch]=1
        # else:
        #     d[ch]+=1
        d[ch]=d.get(ch,0)+1
    print(d)
    return [k for k,v in d.items() if v==1]
print(unique_char('aabbcd'))

# Input: "abab" → Output: [1, 1, 0, 0]
# input - "ababb" → Output: [1,2,0,1,0]

def char_count(word):
    lst=[]
    for i in range(len(word)):
        count=0
        for j in range(i,len(word)):
            if word[i]==word[j]:
                count+=1
        lst.append(count-1)
    return lst

# print(char_count('ababb'))
    