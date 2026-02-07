def func(s):
    out=[]
    for ch in s:
        if str(ch).isdigit() and ch>120:
            out.append(ch)
        elif str(ch).isalpha():
            out.append(ch[::-1])
    return out
            
in_str  = [110, 125, "hai", 200, "hello", 300, 126, 140.5, 80]
# output : [125, "iah", 200, "olleh", 300, 126]

print(func(in_str))

def flatten_lst(lst):
    out=[]
    for item in lst:
        if isinstance(item,list):
            out.extend(flatten_lst(item))
        else:
            out.append(item)
    # out=[item for i in lst for item in i]
    return out
lst = [1,2,3,[4,5,6],7,8,9]
print(flatten_lst(lst))

def func(s):
    # temp=[]
    out=[]
    for ch in s:
        # print(type(ch))
        # print(ch)
        if ch.isalpha():
            out.append(ch)
        elif ch.isdigit():
            word = out[-1]
            out.append(word*(int(ch)-1))
    return ''.join(out)
    

in_str="a4b3c1"
# out="aabbbc"
print(func(in_str))

def parse_employee_data(inp_str):
    result = {}
    lines = inp_str.split('\n')

    for line in lines:
        line = line.strip()

        # Example: techstar.emp1.name:Venkat
        key, value = line.split(":", 1)
        parts = key.split(".")

        # parts = ['techstar', 'emp1', 'name']
        emp_id = parts[1]        # emp1
        field = parts[2]         # name

        # Initialize employee block
        if emp_id not in result:
            result[emp_id] = {}

        # Convert numeric values to int
        if value.isdigit():
            value = int(value)

        result[emp_id][field] = value

    return result


# INPUT
inp_str = '''techstar.emp1.name:Venkat 
techstar.emp1.age:24
techstar.emp1.height:165  
techstar.emp1.mob_no:987654
techstar.emp2.name:Venkat 
techstar.emp2.age:24
techstar.emp2.height:165  
techstar.emp2.mob_no:987654'''

print(parse_employee_data(inp_str))


class Parent:
    def __init__(self):
        print("I am parent")
    
class Child(Parent):
    def __init__(self):
        super().__init__()
        print("I am child")


obj = Child()