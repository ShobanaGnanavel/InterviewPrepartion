import threading
import time

def print_numbers():
    for i in range(1,10):
        print(i)
        time.sleep(0.5)

def print_words():
    for i in "abcdefghijklmn":
        print(i)
        time.sleep(0.5)
    

t1=threading.Thread(target=print_numbers)
t2=threading.Thread(target=print_words)

t1.start()
t2.start()

t1.join()
t2.join()

print('Completed')

# thread-safety when accessing shared resources in Python

# You can use locks, like threading.Lock, to ensure that only one thread accesses a shared resource at a time.

import threading

lock = threading.Lock()
counter = 0

def increment_counter():
    global counter
    with lock:
        counter += 1
        print(counter)

threads = []
for _ in range(10):
    thread = threading.Thread(target=increment_counter)
    thread.start()
    threads.append(thread)

for thread in threads:
    thread.join()

# difference between a Thread and a ThreadPoolExecutor in Python

# While Thread allows you to manage individual threads, ThreadPoolExecutor from the concurrent.
# futures module provides a higher-level interface for asynchronously executing callables. It manages a pool of worker threads, which can be more efficient than spawning a new thread for every task, especially for a large number of small tasks.

from concurrent.futures import ThreadPoolExecutor

def task(n):
    return n * n

with ThreadPoolExecutor(max_workers=4) as executor:
    results = list(executor.map(task, range(10)))

print(results)

# Default max_workers value
# For ThreadPoolExecutor
# min(32, os.cpu_count() + 4)
# 📌 Example:
# If CPU cores = 4 → max_workers = 8
# If CPU cores = 16 → max_workers = 20
# Maximum cap = 32

# Semaphore, and how can it be useful in threading
# A Semaphore is a synchronization primitive that maintains a count between zero and a given initial value. It provides a release() method to increase the count and an acquire() method to decrease it. Semaphores can be used to control access to a resource with limited capacity, like a network connection or a database.

import threading

semaphore = threading.Semaphore(2)

def access_resource(tid):
    print(f"Thread {tid} waiting")
    with semaphore:
        print(f"Thread {tid} accessing")
        # simulate some work
        threading.sleep(2)
    print(f"Thread {tid} releasing")

threads = [threading.Thread(target=access_resource, args=(i,)) for i in range(4)]

for thread in threads:
    thread.start()

for thread in threads:
    thread.join()

#  deadlock and how can you avoid it?

# Answer: A deadlock is a situation in which two or more threads are unable to proceed with their execution because each is waiting for the other to release a resource. Deadlocks can be avoided by:

# Ensuring that locks are always acquired in a fixed order.
# Using timeouts when trying to acquire locks.
# Deadlock detection, where the system periodically checks for deadlock conditions and breaks them.
# An example of a potential deadlock situation:

import threading

lock1 = threading.Lock()
lock2 = threading.Lock()

def worker1():
    with lock1:
        with lock2:
            print("Worker 1")

def worker2():
    with lock2:  # If worker1 and worker2 try to acquire the locks at the same time, a deadlock can occur.
        with lock1:
            print("Worker 2")

# How can you share data between threads?

# Answer: Data can be shared between threads using global variables or by passing data structures like lists or dictionaries to the thread functions. However, care must be taken to synchronize access to shared data to prevent race conditions.

import threading

data = []

def worker(value):
    global data
    data.append(value)

threads = [threading.Thread(target=worker, args=(i,)) for i in range(5)]
for thread in threads:
    thread.start()

for thread in threads:
    thread.join()

print(data)

# What is a Condition object in threading, and how is it used?

# Answer: A Condition object provides a way for one thread to wait for a condition to be satisfied by another thread. It uses a lock internally and provides methods like wait(), notify(), and notify_all().

import threading

condition = threading.Condition()
data = []

def producer():
    for i in range(5):
        with condition:
            data.append(i)
            condition.notify()

def consumer():
    with condition:
        while not data:
            condition.wait()
        print(data.pop(0))

thread1 = threading.Thread(target=producer)
thread2 = threading.Thread(target=consumer)

thread1.start()
thread2.start()

thread1.join()
thread2.join()

# What is a Barrier in threading?

# Answer: A Barrier is a threading primitive that blocks until a specified number of threads have reached it. Once that number is reached, all waiting threads are released simultaneously.

import threading

barrier = threading.Barrier(3)

def worker(tid):
    print(f"Thread {tid} waiting")
    barrier.wait()
    print(f"Thread {tid} proceeding")

threads = [threading.Thread(target=worker, args=(i,)) for i in range(3)]

for thread in threads:
    thread.start()

for thread in threads:
    thread.join()

# What is a race condition? Provide an example.

# Answer: A race condition occurs when two or more threads can access shared data and try to change it at the same time. The result of the change depends on the timing of how the threads run.

import threading

counter = 0

def increment():
    global counter
    for _ in range(1000000):
        counter += 1

thread1 = threading.Thread(target=increment)
thread2 = threading.Thread(target=increment)

thread1.start()
thread2.start()

thread1.join()
thread2.join()

print(counter)  # Expected 2000000, but due to race condition, the result might be different.

def task(n):
    if n == 3:
        raise ValueError("Error in task 3")
    return n

with ThreadPoolExecutor(max_workers=3) as executor:
    futures = [executor.submit(task, i) for i in range(5)]

    for f in futures:
        try:
            print(f.result())
        except Exception as e:
            print("Exception:", e)
