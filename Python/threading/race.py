import threading

lock = threading.Lock()
count = 0
def increase():
    global count
    for i in range(10):
        with lock:
            count += 1
        
t1 = threading.Thread(target=increase)
t2 = threading.Thread(target=increase)

t1.start()
t2.start()

t1.join()
t2.join()
print(count)