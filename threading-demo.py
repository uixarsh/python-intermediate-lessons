import threading
import concurrent.futures
import time

# CPU Bound and i/o bound tasks
# cpu bound : crunching a lot of numbers and using the cpu
# io bound : waiting for input and output operations to be completed and not really using cpu (for ex: reading writing from file system, n/w operations (downloading))

# THREADING : benefits when our tasks are IO Bound i.e., we are waiting for Input output operations (for ex: collecting data from disk, n/w operations)
# now if our tasks are doing a lot of data crunching and are cpu bound then we don't benefit using threading as some programs adding overhead cost while creating and destroying threads
# if a task is cpu bound then we are likely to use Multiprocessing i.e., running in parallel

# When we run something concurrently using thread it just gives the illusion of running code at the same time when it comes to a point of waiting around it just moves on with the script and run other code while the io operations gets finished.

def do_something():
    print('Sleeping 1 second ....')
    time.sleep(1)
    print('Done Sleeping')

def do_something_sec(seconds : float):
    print(f'Sleeping for {seconds} second(s) ....')
    time.sleep(seconds)
    print('Done sleeping')

def do_something_threadpool(seconds : float):
    print(f'Sleeping for {seconds} second(s) ....')
    time.sleep(seconds)
    return f'Done sleeping ... {seconds}'

def run_synchronous_task():
    start = time.perf_counter()

    do_something()
    do_something()
    do_something()

    finish = time.perf_counter()
    print(f'Finished in {round(finish-start, 2)} seconds(s)')

def running_with_threads_without_join ():
    '''
    Sleeping 1 second ....
    Sleeping 1 second ....
    Finished in 0.0 seconds(s)
    Done Sleeping
    Done Sleeping

    We got this output because it started both of those threads and while those threads were sleeping 
    our script ran concurrently continued on with the rest of the script
    so it immediately came down and printed out our finished time in 0.0 secs
    '''
    start = time.perf_counter()

    t1 = threading.Thread(target=do_something)
    t2 = threading.Thread(target=do_something)

    t1.start()
    t2.start()

    finish = time.perf_counter()
    print(f'Finished in {round(finish-start, 2)} seconds(s)')

def running_with_threads_with_join ():
    '''
    Sleeping 1 second ....
    Sleeping 1 second ....
    Done Sleeping
    Done Sleeping
    Finished in 1.0 seconds(s)

    Wait until the thread finished executing tasks
    '''
    start = time.perf_counter()

    t1 = threading.Thread(target=do_something)
    t2 = threading.Thread(target=do_something)

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    finish = time.perf_counter()
    print(f'Finished in {round(finish-start, 2)} seconds(s)')

def running_thread_in_loop ():
    '''
    1. can't use t.join() inside the loop basically it means we are waiting synchronously...
    '''
    start = time.perf_counter()

    thd = []
    for _ in range(10):
        t = threading.Thread(target=do_something)
        t.start()
        thd.append(t)

    for t in thd:
        t.join()

    finish = time.perf_counter()
    print(f'Finished in {round(finish-start, 2)} seconds(s)')

def running_thread_with_args ():
    '''
    1. can't use t.join() inside the loop basically it means we are waiting synchronously...
    '''
    start = time.perf_counter()

    thd = []
    for _ in range(10):
        t = threading.Thread(target=do_something_sec, args=[1.5])
        t.start()
        thd.append(t)

    for t in thd:
        t.join()

    finish = time.perf_counter()
    print(f'Finished in {round(finish-start, 2)} seconds(s)')


def threadpool_basic():
    # LATEST WAY : ThreadPool Executor
    start = time.perf_counter()
    with concurrent.futures.ThreadPoolExecutor() as executor:
        f1 = executor.submit(do_something_threadpool, 1)
        f2 = executor.submit(do_something_threadpool, 1)
        # submit methods schedules a function to be executed and returns a future object
        # a future object encapsulates the execution of a function and allows us to check in on it after its been scheduled so we can check if its (running, done, check_result)
        # if we check the result it will give us the return value of the function
        print(f1.result())
        print(f2.result())
    finish = time.perf_counter()
    print(f'Finished in {round(finish-start, 2)} seconds(s)')

def threadpool_loop():
    start = time.perf_counter()
    with concurrent.futures.ThreadPoolExecutor() as executor:
        rslt = [executor.submit(do_something_threadpool, 1) for _ in range(10)]
        
        for f in concurrent.futures.as_completed(rslt): # as_complted returns an iterator
            print(f.result())
    finish = time.perf_counter()
    print(f'Finished in {round(finish-start, 2)} seconds(s)')

def threadpool_loop_exp_2():
    start = time.perf_counter()
    with concurrent.futures.ThreadPoolExecutor() as executor:
        secs = [5,4,3,2,1]
        rslt = [executor.submit(do_something_threadpool, s) for s in secs]
        
        for f in concurrent.futures.as_completed(rslt): # as_complted returns an iterator
            print(f.result())
    finish = time.perf_counter()
    print(f'Finished in {round(finish-start, 2)} seconds(s)')

def threadpool_exp_3():
    start = time.perf_counter()
    with concurrent.futures.ThreadPoolExecutor() as executor:
        secs = [5,4,3,2,1]
        results = executor.map(do_something_threadpool, secs)
        # it returns the results in the order they are started so if we started with 5 seconds it will return in that order
        # map returs the results not future object

        for res in results:
            print(res)
    finish = time.perf_counter()
    print(f'Finished in {round(finish-start, 2)} seconds(s)')

if __name__ == '__main__':
    # run_synchronous_task()
    # running_with_threads_without_join()
    # running_with_threads_with_join()
    # running_thread_in_loop()
    # running_thread_with_args()
    # threadpool_basic()
    # threadpool_loop()
    # threadpool_loop_exp_2()
    threadpool_exp_3()