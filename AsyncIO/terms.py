import asyncio
import time

# Asyncio is single threaded and runs on a single process
# it uses cooperative multitasking where task voluntrarily give up control

def sync_function(test_param : str) -> str:
    print("This is a Synchronous Function")
    time.sleep(0.1)
    return f"Sync Result : {test_param}"

# Coroutine Function
async def async_test_function(test_param : str) -> str:
    print("This is an async coroutine function")
    await asyncio.sleep(0.1)
    return f"Async Result : {test_param}"

async def main():
    # We can't use await with sync functions
    # as sync libraries don't have the mechanism to work with the event loop 
    # they don't know how to yield control over and resume later

    # sync_result = sync_function("Test")
    # print(sync_result)


    #### FUTURES #####
    loop = asyncio.get_running_loop()
    future = loop.create_future()   # A promise like object
    print(f"Empty Future {future}")

    future.set_result("Future Result : Test")
    future_result = await future    
    # when you are await something you are telling the event loop to pause the execution of the current function and yield control back to the event loop
    # which can then run another task and it will stay suspended until this awaitable is complete.
    print(future_result)

    # In python there are 3 types of awaitable object
    # 1. Coroutines : Which are created when you call an async function
    # 2. Tasks : These are wrappers around coroutines that are scheduled on the event loop
    # 3. Futures : Low level objects representing eventual results.

    #### COROUTINES ####
    # Functions whose executions we can pause
    # 2 terms:
    # Coroutine function : async def kwds
    # Coroutine object : awaitable which gets returned when you call that function
    coroutine_obj = async_test_function("Test")
    print(coroutine_obj)

    coroutine_result = await coroutine_obj
    print(coroutine_result)

    #### TASKS ####
    # Task are wrapped coroutines that can be executed independently
    # You are actually trying to run a coroutine concurrently
    # when you create_task it is handed over to event loop and scheduled to run whenever it gets a chance
    # task will keep track whether coroutine executed sucessfully, raised an error etc.
    # you can queue up multiple tasks with the asyncio and then the event loop will be aboe to run them whenever it's ready
    task = asyncio.create_task(async_test_function("Test"))
    print(task)

    task_result = await task
    print(task_result)


if __name__ == "__main__":
    # We can't run an async function directly so what we need is an event loop
    # Event loop : Engine that run and manages asynchronous functions 
    # think of it as a scheduler it keeps tracks of all the tasks and when a task is suspended just bcoz it is waiting for something else control returns to the event loop which then finds another task to start or resume.
    asyncio.run(main())