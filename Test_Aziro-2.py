# Person1 put 70 in the wallet, Person2 spend 50.
# Person1 put 70 again, Person2 spend 50. sequence repeats.

# input:
# 70 50 - first two transaction
# 5  - total number of transaction

# output ( Amount in the wallet )
# 70 20 90 40 110

# {"deposit": [70,90,110], "spend": [20, 40]}
from collections import defaultdict
def transaction():
   
    deposited=70
    spend=50
    amount=0
    lst=[deposited]
    n=1
    out=defaultdict(list)
    while n<5:
        remaining=lst[-1]-spend
        lst.append(remaining)
        n+=1
        amount=lst[-1]+deposited
        lst.append(amount)
        n+=1
    for i,num in enumerate(lst):
        if i%2!=0:
            out['deposit'].append(num)
        else:
            out['spend'].append(num)
    # print(deposit,spend)
    # out['deposit']=deposit
    # out['spend']=spend
        # print(n)
    return out

# print(transaction())


input={ 'apple' : 10, 'mango' : 15, 'grape' : 20, 'orange' : 10, 'banana' : 20}
# output={ 'apple' : 10, 'mango' : 15, 'grape' : 20}

def remove_duplicates(data):
    seen=set()
    out={}
    for key,value in data.items():
        if value not in seen:
            out[key]=value
        seen.add(value)
    return out

# print(remove_duplicates(input))

def sum_data(*data,**nums):
    for d in data:
        print(d)
    for k,v in nums.items():
        print(k,v)

# sum_data(1,2,3,a='apple',b='banana')

# count the number of factors
# input
number = [2,3,4,5,6,7,8]

# output
# [1,1,2,1,3,1,3]
def factors(nums):
    out=[]
    for i in range(len(nums)):
        count=1
        for j in range(len(nums)):
            if nums[i]>nums[j]:
                if nums[i]%nums[j]==0:
                    count+=1
        out.append(count)
    return out
# print(factors(number))

# Classes need to be used : Vehicle, car, bus
# Define a property that must have the same value for all class instance (object)
# Color parameter is the class variable remaining instance variable.
# Create object for child class only
# implement constructor and destructor.

# Output
# car class output
# Color: White, name: Volvo, Speed: 180, model: 12
# bus class output
# Color: White, name: bmw, Speed: 200, model: 10

# from ABC import AbstractBaseClass,abstractmethod
class Vehicle:
    def __init__(self,color,name,speed,model):
        self.color=color
        self.name=name
        self.speed=speed
        self.model=model
   
class Car(Vehicle):
    def __init__(self,color,name,speed,model):
        
        super().__init__(color,name,speed,model)
        # super().__init__(self.color,self.name,self.speed,self.model)
        print(self.color,self.name,self.speed,self.model)
    
    def __add__(self,other):
        # return Car(self.speed+other.speed)
        if not isinstance(other, Car):
            return NotImplemented

        return Car(
            name=f"{self.name}-{other.name}",
            color="Mixed",
            model="Mixed",
            speed=self.speed + other.speed
        )
   
    def __del__(self):
        print('destructor')

        
class Bus(Vehicle):
    def __init__(self,color,name,speed,model):
        super().__init__(color,name,speed,model)
        print(self.color,self.name,self.speed,self.model)

car1=Car("White","Volvo",180,12)
car2=Car("White","Volvo",180,12)
car3=Car("White","Volvo",180,12)
car4=car1+car2+car3
print(car4.speed)