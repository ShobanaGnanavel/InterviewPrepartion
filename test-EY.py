def second_largest_num(nums):
    first, second = nums[0], 0
    for n in nums:
        if first > n:
            second = first
            first = second
        elif second > n and n != first:
            second = n

class A:
    def show(self):
        print("A")

class B:
    def show(self):
        print("B")

class C(A, B):
    pass

# C().show()
# print(C.mro())

class A:
    def process(self):
        print("Process in A")

class B:
    def process(self):
        print("Process in B")

class C(A, B):
    def process(self):
        print("Process in C")
        super().process()

C().process()

