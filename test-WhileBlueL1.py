# Odd numbers between 1 and 100 divisible by 5(Divisor) without remainder


# 1-25-Even Numbers-
# 26-50-Odd Numbers - 
# 51-75-Even Numbers - 
# 76-100 - Odd Numbers -

# def even_numbers(start,end):
#     return [i for i in range(start,end) if i%2==0]
# def odd_numbers(start,end):
#     return [i for i in range(start,end) if i%2!=0]
    
# def main():
#     start_num=int(input('Enter the Starting Number: '))
#     end_num=int(input('Enter the Ending Number: '))
#     range_=int(input("Enter the range: "))
#     counter=0
#     prev_num=start_num
#     for i in range(start_num,end_num+range_,range_):
#         if counter>0:
#             if counter%2==0:
#                 print(f"{prev_num}-{i-1} - Even Numbers - {even_numbers(prev_num,i)}")
#             else:
#                 print(f"{prev_num}-{i-1} - Odd Numbers - {odd_numbers(prev_num,i)}")
#             prev_num=i
#         counter+=1
#     # print(f"26-50 - Odd Numbers - {odd_numbers(26,50)}")
#     # print(f"51-75 - Even Numbers - {even_numbers(51,75)}")
#     # print(f"75-100 - Odd Numbers - {odd_numbers(75,100)}")
# main()

# Vasanthi-71
# Shan-51
# Vani-49
# Bose-20
# Gopika -18

# Eldest Member of the Family - Vasanthi - 71
# Youngest Member of the Family - Gopika - 18
from collections import defaultdict
def main():
    # input_string=input().split()
    input_string = '''
    Vasanthi-71
    Shan-51
    Vani-49
    Bose-20
    Gopika-18'''
    d=defaultdict(list)
    for data in input_string.split():
        # print(data)
        # print(data.split('-'))
        key,value=data.split('-',1)
        d[key].append(value)
    # print(d)
    # max_na=max(d,key=d.get)
    # min_na=min(d,key=d.get)
    # print(f"Eldest Member of the Family - {max_na} - {d[max_na]}")
    # print(f"Youngest Member of the Family - {min_na} - {d[min_na]}")
    # print(d)
    data = d.keys()
    # print(data)
    for key,value in d.items():
        temp=[]
        for p in data:
            if key != p:
                # print(p)
                # print(d[p])
                # print(abs(int(d[p][0])-int(value[0])))
                temp.append((p,abs(int(d[p][0])-int(value[0]))))
        value.append(temp)
    # print(d)
    
    for key,value in d.items():
        print(f"{key}-{value[0]}-{value[1]}")
main()

# Vasanthi-71(Shan-20,Vani-22,Bose-51,Gopika-53)
# Shan-51(Vasanthi-20,Vani-2,Bose-31,Gopika-33)
# Vani-49(Vasanthi-22,Shan-2,Bose-29,Gopika-31)
# Bose-20(Vasanthi-51,Shan-31,Vani-29,Gopika-2)
# Gopika-18(Vasanthi-53,Shan-33,Vani-31,Bose-2)


