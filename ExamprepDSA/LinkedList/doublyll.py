class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None

class DBlyLL:
    def __init__(self):
        self.head = None
        self.tail = None
    
    def append(self, data):
        newnode = Node(data)
        if self.head is None:
            self.head = self.tail = newnode
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = newnode
        newnode.prev = current
        self.tail = newnode
        
        
    def display(self):
        if self.head is None:
            return
        current = self.head
        while current:
            print(current.data, end = " ")
            current = current.next
        print()
            
    def insert(self, data, pos):
        newnode = Node(data)
        
        if pos == 1:
            newnode.next = self.head            
            if self.head:
                if newnode.next:
                    newnode.next.prev = newnode
                else:
                   self.tail = newnode
            self.head = newnode
            return
            
        
        else:
            current = self.head
            for i in range(1, pos-1):
                current = current.next
            newnode.next = current.next
            current.next = newnode
            newnode.prev = current
            newnode.next.prev = newnode
            
    def delete(self, val):
        if self.head.data == val:
            self.head = self.head.next
            if self.head:
                self.head.prev = None
        current = self.head
        
        while current.next is not None:
            if current.next.data == val:
                current.next = current.next.next
                if current.next:
                    current.next.prev = current
                return
            current = current.next

    def search(self, val):
        if self.head is None:
            return
        else:
            isfound = False
            current = self.head
            while current is not None:
                if current.data == val:
                    isfound = True
                current = current.next
                
            if isfound:
                print("Node found")
                
    def rev(self):
        if self.head is None:
            return
        current = self.tail
        while current:
            print(current.data, end = " ")
            current = current.prev
        print()
            
    def sort(self):
        current = self.head
        while current is not None:
            temp = current.next
            while temp is not None:
                if current.data > temp.data:
                    current.data, temp.data = temp.data, current.data
                temp = temp.next
            current = current.next
        
        
l1 = DBlyLL()
l1.append(10)
l1.append(20)
l1.append(30)
l1.display()
l1.insert(5, 3)
l1.display()

# l1.delete(10)
# l1.display()

l1.search(30)

# l1.rev()

l1.sort()
l1.display()

