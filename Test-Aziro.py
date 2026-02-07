arr=[1,2,3,4,5,6,7,8,9,10]
res=[n if n%2==0 else 'ODD' if n!=5 else 'MID' for n in arr ]
print(res)

s = "hello"
rev = ""
for ch in s:
    rev = ch + rev

print(rev)
