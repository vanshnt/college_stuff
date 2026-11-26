import threading
import time


# 4. Sequential execution: Write two functions, each printing a start message, 
# sleeping for 2 seconds, and printing a completion message. Call them sequentially and measure the total time.


# def task(name):
#     print(f"{name} started")
#     time.sleep(2)
#     print(f"{name} ended")

# task("Task 1")
# task("Task 2")

# print("All task done!")


# 5. Two threads: Modify Question 4 to run the functions using two threads. 
# Start both threads and use join() to wait for both. Measure and compare the time.



# def task(name):
#     print(f"Starting: {name}")
#     time.sleep(2)
#     print(f"{name} Completed!")


# t1 = threading.Thread(target=task, args=("Thread1",))
# t2 = threading.Thread(target=task, args=("Thread2",))
# end = time.time()
# t1.start()
# t2.start()

# t1.join()
# t2.join()
# print("Process done!")



# 6. Thread arguments: Write a function display_student(name, roll_number) 
# that prints a student's name and roll number. Run it in a thread by passing arguments using args.


# def display(name, roll_no):
#     print(f" Name: {name} \n Roll no: {roll_no}")
#     print()

# s1 = threading.Thread(target=display, args=("Vansh", 2601023))
# s2 = threading.Thread(target=display, args=("Atharv", 2601056))

# s1.start()
# s2.start()


# 7. Three threads: Create three functions named download_file, send_email, 
# and generate_report. Simulate each task using sleep() with different durations. 
# Run all three using threads and wait for all of them using join().


# def sum(num1, num2):
#     print("calculating sum")
#     time.sleep(3)
#     print("sum: ", num1+num2) 
# def diff(num1, num2):
#     print("calculating difference")
#     time.sleep(2)
#     print("difference: ", num1-num2) 
# def pro(num1, num2):
#     print("calculating product")
#     time.sleep(4)
#     print("product: ", num1*num2) 
    
# summ = threading.Thread(target=sum, args=(3,2))
# diffe = threading.Thread(target=diff, args=(3,2))
# prod = threading.Thread(target=pro, args=(3,2))

# summ.start()
# diffe.start()
# prod.start()

# summ.join()
# diffe.join()
# prod.join()
# print("Calculation completed")


# 8. Shared counter with lock: Create a shared counter starting at zero. 
# Use two threads to increase it 50,000 times each. Protect the increment using threading.Lock() 
# and print the final count.

count = 0

lock = threading.Lock()
def counter():
    global count
    
    for i in range(50000):
        with lock:
            count +=1
            
t1 = threading.Thread(target=counter)
t2 = threading.Thread(target=counter)

t1.start()
t2.start()

t1.join()
t2.join()
print("Final count: ", count)