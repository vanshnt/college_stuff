import threading
import time

def process1(name):
    print("Pro 1 started", name)
    time.sleep(5)
    print("pro 1 ended")
def process2():
    print("Pro 2 started")
    time.sleep(3)
    print("pro 2 ended")
def process3():
    print("Pro 3 started")
    time.sleep(2)
    print("pro 3 ended")

t1 = threading.Thread(target=process1, args=("Vansh",))
t1.start()
t2 = threading.Thread(target=process2)
t2.start()
t3 = threading.Thread(target=process3)
t3.start()
    
t1.join()
t2.join()
t3.join()
print("all processes completed")