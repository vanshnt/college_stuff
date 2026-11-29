class Node:
    def __init__(self, data, priority):
        self.data = data
        self.next = None
        self.priority = priority
        
class pq:
    def __init__(self):
        self.head = None
    
    def isEmpty(self):
        if self.head is None:
            return True
        
    def enqueue(self, data, priority):
        newnode = Node(data, priority)
        #if queue is empty
        if self.isEmpty():
            self.head = newnode
        # if newnode has more priority then head
        elif priority < self.head.priority:
            newnode.next = self.head
            self.head = newnode
            
        # if newnode has inbeteen 
        else:
            current = self.head
            
            while current.next is not None and current.next.priority <= priority:
                current = current.next
                
            newnode.next = current.next
            current.next = newnode
            
    def display(self):
        if self.isEmpty():
            print("Queue is empty")
        current = self.head
        while current:
            print(current.data, "Priority: ", current.priority)
            current = current.next
        print()
        
    def dequeue(self):
        if self.isEmpty():
            print("Queue Empty")
        print(self.head.data, "Dequeued")
        self.head = self.head.next
    
pq = pq()
pq.enqueue("A", 2)
pq.enqueue("C", 1)
pq.enqueue("B", 3)
pq.display()
pq.dequeue()
pq.display()
            
            
        
        