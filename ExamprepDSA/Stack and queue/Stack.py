class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
class stack:
    def __init__(self):
        self.top = None
    
    def isempty(self):
        if self.top is None:
            return True
        
    def push(self, data):
        newnode = Node(data)
        newnode.next = self.top
        self.top = newnode
        # print("Pushed element: ", self.top.data)
    
    def display(self):
        if self.isempty():
            return
        
        current = self.top
        while current:
            print(current.data, end = " ")
            current = current.next
        print()
        
    def pop(self):
        if self.isempty():
            print("Empty stack")
            return
        print("Popped element: ", self.top.data)
        self.top = self.top.next
        
    def peek(self):
        if self.isempty():
            print("Empty Stack")
        print("Topmost element: ", self.top.data)
    
    def reverse(self):
        temp = self.top
        while temp:
            newnode = temp.data
            st1.push(newnode)
            temp = temp.next
            
s = stack()
st1= stack()
s.push(10)
s.push(20)
s.push(30)
# s.display()
# s.pop()

# s.display()
# s.peek()

s.reverse()
s.display()
st1.display()