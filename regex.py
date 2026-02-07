import re

test='''
Shobana
9985671378
123, Main street, chennai 600012
shobana@company.com

ArunKumar
7890982345
457, side street, pakkam 600891
arun@test.com
'''

names='''
Mr. Schafer
Mr Smith
Ms David
Mrs. Robinson
Mr. T
'''
# name_pattern=re.compile(r'[A-Za-z]+')
# # names=name_pattern.findall(test)
# names = re.findall(r'([A-Za-z]+)\s*\n\d{10}', test)
# print(names)
# phone_pattern= re.compile(r'\d{10}')
# phoneNumbers=phone_pattern.findall(test)
# print(phoneNumbers)
# mail_pattern=re.compile(r'[a-z]+@[a-z]+\.com')
# mail_id=mail_pattern.findall(test)
# print(mail_id)

pattern=re.compile(r'Mr\.?\s[A-Z]\w*')
print(re.findall(r'Mr\.?\s[A-Z]\w*',names)) # return in list
matches=pattern.finditer(names) # return in match object 
for match in matches:
    print(match)

print(re.search(r"\d+", "abc123xyz"))

for m in re.finditer(r"\d+", "a1 b22"):
    print(m.group(), m.start(), m.end())

print(re.sub(r"\d+", lambda m: str(int(m.group())*2), "10 20"))

print(re.findall(r"\b123\b", "cat123 12345 scatter caterpillar"))

print(re.findall(r"\Bcat\B", "scattered"))
