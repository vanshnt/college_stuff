class Node():
    def __init__(self, data):
        self.data = data
        self.next = None
    
class Linked():
    def __init__(self):
        self.head = None
        
    def append(self, data):
        newnode = Node(data)
        if self.head is None:
            self.head = newnode
        else:
            temp = self.head
            while temp.next is not None:
                temp = temp.next
            temp.next = newnode
    def pri(self):
        if self.head is None:
            print("LinkedList is empty")
            return
        else:
            current = self.head
            while current:
                print(current.data, end=" ")
                current = current.next
                
    def insert(self, data, pos):
        newnode = Node(data)
        current = self.head
        if pos == 1:
            newnode.next = self.head
            self.head = newnode
            return
        else:
            for i in range(1, pos-1):
                current = current.next
                if current.next is None:
                    current.next = newnode
                    return
            newnode.next = current.next
            current.next = newnode
    
    def delete(self, value):
        current = self.head
        if self.head is None:
            print("Linked List Empty")

        if self.head.data == value:
            self.head = self.head.next
            return
        
        while current.next is not None:
            if current.next.data == value:
                current.next = current.next.next
                return
            current = current.next
            
        print("Node not present!")
    
    def sortt(self):
        if self.head is None:
            return
        current = self.head
        while current is not None:
            index = current.next
            while index is not None:
                if current.data > index.data:
                    current.data, index.data = index.data, current.data
                index = index.next
            current = current.next
            

    def reverse(self):
        prev = None
        current = self.head
        while current:
            nextnode = current.next
            current.next = prev
            prev = current
            current = nextnode
        self.head = prev
        
        
t1 = Linked()
t1.append(30)
t1.append(10)
t1.append(40)
t1.append(20)
t1.pri()
print()
t1.insert(1, 1)
t1.insert(50, 5)
t1.insert(990, 7)
t1.pri()

print()
t1.delete(40)
t1.delete(1)
t1.pri()

print()
t1.sortt()
t1.pri()

print()
t1.reverse()
t1.pri()