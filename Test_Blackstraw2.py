sample={"a":"apple","b":"ball","c":"cat"}
def reverse_data(data):
    out={}
    for key,value in sample.items():
        out[value]=key
    return out
# print(reverse_data(sample))

class Car:
    def __init__(self,color,driver):
        self.color=color
        self.driver=driver
    
    def __add__(self,other):
        return Car(self.color+other.color,self.driver+other.driver)

c1=Car("black","driver1")
c2=Car("White","driver2")
c3=c1+c2
print(c3)


# order, order_id,customer_id,amount
# select count(order_id),sum(amount) from orders
# groupby customer_id