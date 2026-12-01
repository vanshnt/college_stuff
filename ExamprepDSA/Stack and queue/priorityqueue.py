class Node:
    def __init__(self, data, priority):
        self.data = data 
        self.next = None
        self.priority = priority
    
class pq:
    def __init__(self):
        self.head = None
        self.back = None
        
    def isEmpty(self):
        return self.head is None

    def enqueue(self, data, priority):
        newnode = Node(data, priority)
        if self.isEmpty():
            self.head = newnode
            
        elif self.head.priority > priority:
            newnode.next = self.head
            self.head = newnode
        
        else:
            current = self.head
            
            while current.next is not None and current.next.priority <= priority:
                current = current.next
                
            newnode.next = current.next
            current.next = newnode
            
            if newnode.next is None:
                self.tail = newnode
                
                
    def display(self):
        if self.isEmpty():
            print("Queue Empty")
        current = self.head
        while current:
            print(current.data, "Priority: ", current.priority)
            current = current.next
        print()

    def dequeue(self):
        if self.isEmpty():
            print("Queue Empty")
            return
        print(self.head.data, " Dequeued")
        self.head = self.head.next
        
    

q = pq()
q.enqueue(10, 3)
q.enqueue(40, 2)
q.enqueue(80, 5)
q.enqueue(20, 1)
q.enqueue(270, 4)
q.enqueue(999, 10)
q.display()
q.dequeue()
q.dequeue()
q.dequeue()
print()
q.display()