class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
    
class Queue:
    def __init__(self):
        self.head = None
        self.back = None
        
    def isEmpty(self):
        return self.head is None

    def enqueue(self, data):
        newnode = Node(data)
        if self.isEmpty():
            self.head = self.back = newnode

        
        self.back.next = newnode
        self.back = newnode
        # print("Inserted: ", self.back.data)
            
    
    def dequeue(self):
        if self.isEmpty():
            print("Nothing to dequeue")
        print()
        print(self.head.data, "Dequeued")
        self.head = self.head.next
        
    def display(self):
        if self.isEmpty():
            print("Queue empty")
            return
        
        current = self.head
        print("Queue:")
        while current:
            print(current.data, end = " ")
            current = current.next
            
    def reverse(self):
        lis = []
        current = self.head
        while current:
            lis.append(current.data)
            current = current.next
        self.head = self.back = None
        while len(lis) >0:
            self.enqueue(lis.pop())
        

qu = Queue()

qu.enqueue(10)
qu.enqueue(20)
qu.enqueue(30)
qu.enqueue(40)
qu.enqueue(50)
qu.display()
print()
qu.reverse()
qu.display()