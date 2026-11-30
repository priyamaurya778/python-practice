#Passing arguments to threads
# import threading
# def calculate_square(n):
#     print(f"Square of {n} = {n * n}")
# t1 = threading.Thread(target=calculate_square, args=(5,))
# t2 = threading.Thread(target=calculate_square, args=(10,))
# t1.start()
# t2.start()
# t1.join()
# t2.join()
# print("All calculations completed")




#Create two threads that print numbers from 1 to 5 with a delay of 1 second between each number.
# import threading, time
# def func():
#     for i in range(1, 6):
#         print(i)
#         time.sleep(1)
# t = threading.Thread(target=func)
# t.start()
# t.join()





#Create a daemon thread and observe what happens when the main thread finishes execution.
# import threading, time
# def background_task():
#     while True:
#         print("Daemon thread is running...")
#         time.sleep(1)
# t1 = threading.Thread(target=background_task)
# t1.daemon = True
# t1.start()
# print("Main thread is running...")
# time.sleep(3)
# print("Main thread has finished execution!")
