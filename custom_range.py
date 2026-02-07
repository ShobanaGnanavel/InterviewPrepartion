def my_range(start, stop=None, step=1):
    # Case: if only one argument is given -> treat it as stop
    if stop is None:
        stop = start
        start = 0

    # Step cannot be zero
    if step == 0:
        raise ValueError("step argument must not be zero")

    # Forward counting
    if step > 0:
        while start < stop:
            yield start
            start += step
    # Backward counting
    else:
        while start > stop:
            yield start
            start += step

# for i in my_range(5):
#     print(i)


class MyRange:
    def __init__(self, start, stop=None, step=1):
        if stop is None:
            start, stop = 0, start
        if step == 0:
            raise ValueError("step cannot be 0")

        self.start = start
        self.stop = stop
        self.step = step

    def __iter__(self):
        return self

    def __next__(self):
        if (self.step > 0 and self.start >= self.stop) or (self.step < 0 and self.start <= self.stop):
            raise StopIteration

        value = self.start
        self.start += self.step
        return value

for i in MyRange(1, 5):
    print(i)



        