import traceback
def func1():
    func2()

def func2():
    func3()

def func3():
    x = 10 / 0  # Error occurs here

try:
    func1()
except Exception as e:
    
    traceback.print_exc()
