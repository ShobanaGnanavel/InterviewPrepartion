from functools import wraps


def add_decorator(fun):
    @wraps(fun)
    def wrapper(a, b):
        print(f"add_decorator")
        return fun(a, b)
    return wrapper

def print_decorator(fun):
    @wraps(fun)
    def wrapper(a, b):
        print(f"Function name: {fun.__name__}")
        return fun(a, b)
    return wrapper


@add_decorator
@print_decorator
def add(a, b):
    return a + b

result = add(2, 3)
print(result)


add(2,3)


# 7️⃣ Execution Flow (Very Important for Interview)

# 1️⃣ add_decorator(add)
# 2️⃣ Result passed to print_decorator
# 3️⃣ Final add points to outer wrapper
# 4️⃣ Call → print_decorator.wrapper()
# 5️⃣ Calls inner function → add_decorator.wrapper()
# 6️⃣ Calls original add()