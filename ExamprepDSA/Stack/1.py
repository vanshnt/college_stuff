class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Stack:
    def __init__(self):
        self.top = None

    def isEmpty(self):
        return self.top is None

    # Insert at beginning
    def push(self, data):
        newnode = Node(data)
        newnode.next = self.top
        self.top = newnode

    # Delete from beginning
    def pop(self):
        if self.isEmpty():
            print("Stack is empty")
            return

        x = self.top.data
        self.top = self.top.next
        return x

    # Display top element
    def peek(self):
        if self.isEmpty():
            print("Stack is empty")
        else:
            print("Top element:", self.top.data)

    # Display all elements
    def display(self):
        if self.isEmpty():
            print("Stack is empty")
            return

        current = self.top
        while current:
            print(current.data, end=" ")
            current = current.next
        print()

    # Count elements
    def size(self):
        count = 0
        current = self.top

        while current:
            count += 1
            current = current.next

        return count


s = Stack()

s.push(10)
s.push(20)
s.push(30)

s.display()

print("Popped:", s.pop())
print("Popped:", s.pop())
print("Popped:", s.pop())
print("Popped:", s.pop())

s.display()

s.peek()

print("Size:", s.size())