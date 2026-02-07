# run Python code in parallel


# You can use the multiprocessing module, which allows for the creation of separate processes, or the concurrent.futures module, 
# which provides a high-level interface for asynchronously executing functions using threads or processes.

# If your file name is multiprocessing.py

# ⚠️ That will also cause an error.

# Because Python will try to import your script as the multiprocessing library, breaking everything.

from multiprocessing import Pool

def square(n):
    return n * n

if __name__ == "__main__":
    with Pool(4) as p:
        result = p.map(square, [1, 2, 3, 4, 5])
        print(result)

# 🔍 Explanation

# Pool(processes=3) → run 3 processes in parallel

# pool.map(func, list) → applies the function to each item using multiple processes