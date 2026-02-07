# PythonInternal/execution.py

import sys
import os
import traceback
import inspect
import dis

# Add the parent directory to sys.path so Python can find dunderMethods.py
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

import example

dis.dis(example)
print(example.some_function())

# Example of using frame objects for debugging
def test_frames():
    x = 10
    y = 0
    try:
        result = example.divide(x, y)
    except Exception as e:
        # Get current frame
        current_frame = inspect.currentframe()
        print("\n--- Frame Debug Info ---")
        print("Current function:", current_frame.f_code.co_name)
        print("Local variables:", current_frame.f_locals)
        print("\n--- Traceback ---")
        traceback.print_exc()

test_frames()
