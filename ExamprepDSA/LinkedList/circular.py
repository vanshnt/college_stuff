class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        
class Circular:
    def __init__(self):
        self.front = None
        self.rear = None
        
    def isEmpty(self):
        return self.front is None
    
    def enqueue(self, data):
        newnode = Node(data)
        if self.isEmpty():
            self.front = self.rear = newnode
            newnode.next = self.front
            return

        self.rear.next = newnode 
        self.rear = newnode
        self.rear.next = self.front
        return
    
    
    def display(self):
        if self.isEmpty():
            print("Queue Empty")
            return

        current = self.front
        
        while True:
            print(current.data, end = " ")
            current = current.next
            if current == self.front:
                break
        
    def dequeue(self):
        if self.isEmpty():
            print("Queue Empty")

        elif self.front == self.rear:
            temp = self.front
            self.front = self.rear = None
            del temp
            return
            
        temp = self.front
        self.front = self.front.next
        self.rear.next = self.front
        del temp
        
cq = Circular()
cq.enqueue(10)
# cq.enqueue(20)
# cq.enqueue(30)
# cq.enqueue(40)
# cq.enqueue(50)
cq.display()
cq.dequeue()
print()
cq.display()