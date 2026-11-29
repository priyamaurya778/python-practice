# import threading, time
# def task1():
#     print("Task 1 started")
#     time.sleep(2)
#     print("Task 1 ended")
# def task2():
#     print("Task 2 started")
#     time.sleep(4)
#     print("Task 2 ended")
# t1 = threading.Thread(target=task1)
# t2 = threading.Thread(target=task2)
# t1.start()
# t2.start()
# t1.join()
# t2.join()
# print("All tasks completed")



#Run Two Threads: Create two threads:
#- Thread 1 prints numbers from 1 to 5.
#- Thread 2 prints alphabets from A to E.
# import threading
# def func1():
#     for i in range(1, 6):
#         print(i)
# def func2():
#     for i in "ABCDE":
#         print(i)
# t1 = threading.Thread(target=func1)
# t2 = threading.Thread(target=func2)
# t1.start()
# t2.start()
# t1.join()
# t2.join()



#Create three threads and print the name of the currently executing thread.
import threading
def func():
    print("Current thread : ", threading.current_thread().name)
t1 = threading.Thread(target=func, name="Thread-1")
t2 = threading.Thread(target=func, name="Thread-2")
t3 = threading.Thread(target=func, name="Thread-3")
t1.start()
t2.start()
t3.start()
t1.join()
t2.join()
t3.join()