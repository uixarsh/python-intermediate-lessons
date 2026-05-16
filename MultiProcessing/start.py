import time
import multiprocessing
import concurrent.futures

def do_something():
    print('Sleeping 1 second ....')
    time.sleep(1)
    print('Done Sleeping')

def do_something_sec(seconds : float):
    print(f'Sleeping for {seconds} second(s) ....')
    time.sleep(seconds)
    print('Done sleeping')

def do_something_processpool(seconds : float):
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

def process_exp_1():
    '''
    Finished in 0.01 seconds(s)
    Sleeping 1 second ....
    Sleeping 1 second ....
    Done Sleeping
    Done Sleeping
    '''
    start = time.perf_counter()

    p1 = multiprocessing.Process(target=do_something)
    p2 = multiprocessing.Process(target=do_something)

    p1.start()
    p2.start()

    finish = time.perf_counter()
    print(f'Finished in {round(finish-start, 2)} seconds(s)')

def process_exp_2():
    '''
    Sleeping 1 second ....
    Sleeping 1 second ....
    Done Sleeping
    Done Sleeping
    Finished in 1.01 seconds(s)
    '''
    start = time.perf_counter()

    p1 = multiprocessing.Process(target=do_something)
    p2 = multiprocessing.Process(target=do_something)

    p1.start()
    p2.start()

    p1.join()
    p2.join()

    finish = time.perf_counter()
    print(f'Finished in {round(finish-start, 2)} seconds(s)')

def process_loop_exp_1():
    start = time.perf_counter()
    
    processes = []

    for _ in range(10):
        p = multiprocessing.Process(target=do_something)
        p.start()
        processes.append(p)
    
    for p in processes:
        p.join()

    finish = time.perf_counter()
    print(f'Finished in {round(finish-start, 2)} seconds(s)')

def process_loop_args():
    start = time.perf_counter()
    
    processes = []

    for _ in range(10):
        p = multiprocessing.Process(target=do_something_sec, args=[1.5])
        p.start()
        processes.append(p)
    
    for p in processes:
        p.join()

    finish = time.perf_counter()
    print(f'Finished in {round(finish-start, 2)} seconds(s)')

# PROCESS POOL EXECUTOR
def processpool_basic():
    start = time.perf_counter()

    with concurrent.futures.ProcessPoolExecutor() as executor:
        f1 = executor.submit(do_something_processpool, 1)   # returns future object
        f2 = executor.submit(do_something_processpool, 1)
        print(f1.result())
        print(f2.result())

    finish = time.perf_counter()
    print(f'Finished in {round(finish-start, 2)} seconds(s)')

def processpool_exp_1():
    start = time.perf_counter()

    with concurrent.futures.ProcessPoolExecutor() as executor:
        result = [executor.submit(do_something_processpool, 1) for _ in range(10)]

        for f in concurrent.futures.as_completed(result):
            print(f.result())

    finish = time.perf_counter()
    print(f'Finished in {round(finish-start, 2)} seconds(s)')

def processpool_exp_2():
    start = time.perf_counter()

    with concurrent.futures.ProcessPoolExecutor() as executor:
        secs = [5,4,3,2,1]
        result = [executor.submit(do_something_processpool, s) for s in secs]

        for f in concurrent.futures.as_completed(result):
            print(f.result())

    finish = time.perf_counter()
    print(f'Finished in {round(finish-start, 2)} seconds(s)')

def processpool_exp_3():
    start = time.perf_counter()

    # use context manager
    with concurrent.futures.ProcessPoolExecutor() as executor:
        secs = [5,4,3,2,1]
        result = executor.map(do_something_processpool, secs)

        for res in result:
            print(res)

    finish = time.perf_counter()
    print(f'Finished in {round(finish-start, 2)} seconds(s)')

if __name__ == '__main__':
    # run_synchronous_task()
    # process_exp_1()
    # process_exp_2()
    # process_loop_exp_1()
    # process_loop_args()
    # processpool_basic()
    # processpool_exp_1()
    # processpool_exp_2()
    processpool_exp_3()