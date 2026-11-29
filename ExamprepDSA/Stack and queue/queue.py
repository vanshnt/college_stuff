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
        print("Inserted: ", self.back.data)
            
    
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
    

qu = Queue()

qu.enqueue(10)
qu.enqueue(20)
qu.enqueue(30)
qu.enqueue(40)
qu.enqueue(50)
qu.display()
qu.dequeue()
qu.display()












# class Node:
#     def __init__(self, data):
#         self.data = data
#         self.next = None


# class Queue:
#     def __init__(self):
#         self.front = None
#         self.rear = None

#     def isempty(self):
#         return self.front is None

#     def enqueue(self, data):
#         newnode = Node(data)

#         if self.isempty():
#             self.front = newnode
#             self.rear = newnode
#         else:
#             self.rear.next = newnode
#             self.rear = newnode

#     def dequeue(self):
#         if self.isempty():
#             print("Queue is empty")
#             return

#         temp = self.front
#         print("Deleted:", temp.data)

#         self.front = self.front.next

#         if self.front is None:
#             self.rear = None

#     def peek(self):
#         if self.isempty():
#             print("Queue is empty")
#         else:
#             print("Front:", self.front.data)

#     def display(self):
#         if self.isempty():
#             print("Queue is empty")
#             return

#         temp = self.front

#         while temp is not None:
#             print(temp.data, end=" -> ")
#             temp = temp.next

#         print("None")


# q = Queue()

# q.enqueue(10)
# q.enqueue(20)
# q.enqueue(30)

# q.display()
# q.peek()

# q.dequeue()
# q.display()