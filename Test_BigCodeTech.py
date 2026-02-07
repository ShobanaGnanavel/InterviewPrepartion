# result = []
# for x in range(10):
#     if x % 2 == 0:
#         result.append(x)
# result=[x for x in range(10) if x%2==0]

# result=list(filter(lambda x:x%2==0,range(10)))
# print(result)

# class Singleton:
#     def __new__(cls):
#         if not instance(cls,''):
#             super().__new__(cls)

# class Bank:
#     def __init__(self,amount):
#         self.__balance=amount

#     def get_balance(self):
#         return self.__balance
    
#     def set_balance(balance):
#         self.__balance=balance
# b=Bank(500)
# # print(b.__balance)
# print(b.get_balance())
# def sort_lst(lst,k):
#     # lst=[]
#     for i in range(len(lst)):
#         for j in range(i,len(lst)):
#             if lst[i]<lst[j]:
#                 lst[i],lst[j]=lst[j],lst[i]
#     print(lst)
#     return lst[:k]

# lst = [23,  76, 12, 18, 43, 18, 9, 6, 46, 22]
# k= 4
# print(sort_lst(lst,k))

def target_sum(lst,target):
    temp={}
    for i,num in enumerate(lst):
        if target-num in temp:
            return [temp[target-num],i]
        temp[num]=i
lst = [23,  76, 12, 18, 43, 18, 9, 6, 46, 22]
print(target_sum(lst,55))