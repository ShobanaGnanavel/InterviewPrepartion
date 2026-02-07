import asyncio #import the asyncio library, which allows asynchronous, non-blocking code.

async def func1(): #async def makes this an asynchronous coroutine.
    print("function1 started ")
    await asyncio.sleep(5) #await asyncio.sleep(5) simulates a 5-second non-blocking delay.
    print("function1 Ended")

async def func2():
    print("function2 started ")
    await asyncio.sleep(2)
    print("function2 Ended ")

async def main():
    L= await asyncio.gather(           #asyncio.gather() runs both coroutines concurrently.
        func1(),
        func2()
    )

    print("Main ended")

asyncio.run(main())

# async def → defines async functions
# ✔ await → pauses the coroutine without blocking the whole program
# ✔ asyncio.sleep() → non-blocking delay
# ✔ asyncio.gather() → runs coroutines in parallel
# ✔ asyncio.run() → starts the event loop


# Step-by-step:

# asyncio.run(main()) → Create event loop

# asyncio.gather(func1(), func2())

# Create tasks (Futures)

# Start both coroutines

# func1 sleeps 5s → event loop switches to func2

# func2 sleeps 2s → event loop does something else

# func2 ends → its Future is marked done

# func1 ends → its Future is marked done

# gather collects both results

# Main ends


# Concept	Simple Definition
# Event Loop	The scheduler that manages and runs all async tasks.
# Coroutine	A function that can pause (await) and resume.
# Future	An object representing a result that will be completed in the future.