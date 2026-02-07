# import pandas as pd
# def sql_connection(conn,query):
#     data = pd.read_sql(conn,query)
#     return data

# def write_to_csv(data):
#     data.to_csv('test.csv',index=False)


# if __name__ == "__main__":
#     sql_data=sql_connection()
#     write_to_csv(sql_data)

from collections import Counter

def decorator(fun):
    def wrapper(lst):
        filtered_lst = [i for i in lst if i>10]
        fun(filtered_lst)
    return wrapper

@decorator
def test(lst):
    res=Counter(lst)
    out = [key for key,val in res.items() if val>1]
    return sorted(out)


# select Name,salary from employee where salary ()

# def test1(lst):
#     temp={}
#     for i in lst:
#         if i in temp:
#             temp[lst[i]]=temp[lst[i]]+1
#         temp[lst[i]]=1
#     out = [key for key,val in temp.items() if val>1]
#     for i in range(0,len(out)-1):
#         if out[i]>out[i+1]:
#             out[i-1]=out[i]
#     return out
# lst=[5,5,1,2,1,3,1,5]
# print(test1(lst))


# class Student():
#     def __init__(self,name,id):
#         self.name=name
#         self.id=id
    
#     def display(self):
#         print(f"Name:{self.name} id:{self.id}")

#     @classmethod
#     def cls_method(cls,name):
#         print('Hi {name}.I m class Method')

# class HRDepartment(Student):
#     def __init__(self, name, id):
#         super().__init__(name, id)
#         self.department="HR"





# s1=Student('Shobana',1001)
# s1.display()
# Student.cls_method('Welcome')