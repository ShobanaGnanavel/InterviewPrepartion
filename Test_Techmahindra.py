from collections import defaultdict
# def sort_data(data):
#     # print(data)
#     input_dict={}
#     data_lst=data.split('\n')
#     # print(data_lst)
#     t={}
#     i=1
#     for d in data_lst[1:]:
        
#         if d!='':
#             name,grade=d.split(',')
#             # print(name,group)
            
#             input_dict['name']=name
#             input_dict['grade']=grade
#         t[i]=input_dict
#         i+=1
#     print(t)
#     # sorted_dict=dict(sorted(t.values(),key=lambda x:x['name'],-x['grade']))
#     print(sorted_dict)
    
data = '''
Aima, A
Arjun, A+
Iram, B+
Zia, C
Reah, B
Karan, A
Mithum, B
Ankur, B+
'''

def sort_data(data):
    grade_priority = {
        "A+": 1,
        "A": 2,
        "B+": 3,
        "B": 4,
        "C": 5
    }

    records = []
    for line in data.strip().splitlines():
        name, grade = map(str.strip, line.split(","))
        records.append((name, grade))

    records.sort(key=lambda x: (grade_priority[x[1]], x[0]))

    return "\n".join(f"{name}, {grade}" for name, grade in records)

print(sort_data(data))
# Output:
# -------
# Arjun, A+
# Aima, A
# Karan, A
# Ankur, B+
# Iram, B+
# Reah, B
# Mithum, B
# Zia, C

# Write a function to reverse words in the sentence.

# Reverse the words only.

# Dots, spaces and commas should remain as it is.

# Words will contain aA to zZ characters only and will not contain anything else.

# Delimiters are only dots, spaces and commas.

# Delimiters themselves are not the constituents of the word.

# For example:

# Input (String): My, name. is Basavaraj

# Output (String): yM, eman. si jaravasaB

# Input (String): yM, eman, si. rmI.na. hK,na

# Output (String): My, name, is. Imr.an. Kh,an
data='My, name. is Basavaraj'
data_lst=list(data)
# print(data_lst)
print(''.join(data_lst[::-1]))
def reverse_words(data):
    rev=[]
    t=''
    flag=False
    for ch in data:
        if not ch.isalpha():
            rev.append(t)
            rev.append(ch)
            flag=True
        t=ch+t
        if flag:
            # rev.append(t)
            t=''
            flag=False
        # print(rev)
        
    rev.append(t)       
       
    return ''.join(rev)
    
# print(reverse_words('yM, eman, si. rmI.na. hKna'))
 