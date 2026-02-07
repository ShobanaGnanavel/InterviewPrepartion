import pdb

class Car:
    def __init__(self, name, speed):
        self.name = name
        self.speed = speed

    def accelerate(self, increment):
        # pdb.set_trace()  # Pause here to check values
        self.speed += increment
        return self.speed

car1 = Car("BMW", 200)
print(car1.accelerate(50))

# | Command      | Description                                                                |
# | ------------ | -------------------------------------------------------------------------- |
# | `n`          | Next line — execute current line, go to the next line in the same function |
# | `s`          | Step into — go inside a function call                                      |
# | `c`          | Continue — resume execution until next breakpoint or end                   |
# | `l`          | List — show lines around the current line                                  |
# | `p variable` | Print the value of a variable                                              |
# | `q`          | Quit the debugger                                                          |
# | `b line_no`  | Set a breakpoint at a specific line number                                 |
# | `w`          | Show the current stack trace (where you are in the code)                   |


# Breakpoints Without Modifying Code

# Instead of adding pdb.set_trace(), you can start Python in debug mode:

# python -m pdb myscript.py


# Program runs and stops at the first line

# You can set breakpoints dynamically using (Pdb) commands