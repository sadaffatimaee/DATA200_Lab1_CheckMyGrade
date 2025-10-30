class MyStack:
    def __init__(self):
        self.data = []  

    def push(self, a):
        self.data.append(a)

    def __len__(self):
        return len(self.data)

    def is_empty(self):
        return len(self.data) == 0

    def peek(self):
        if self.is_empty():
            raise IndexError("Stack is empty")
        return self.data[-1]

    def pop(self):
        if self.is_empty():
            raise IndexError("Stack underflow")
        return self.data.pop()
def reverse_file(infile, outfile):
    stack = MyStack()
    with open(infile, "r") as f:
        for line in f:
            stack.push(line)
    with open(outfile, "w") as f:
        while not stack.is_empty():
            f.write(stack.pop())
if __name__ == "__main__":
    
    s = MyStack()
    print("Pushing values 5, 10, 20 onto the stack...")
    s.push(5)
    s.push(10)
    s.push(20)

          
    
    
    print("After pushing 5, 10, 20:", s.data)
    print("Peek (top element):", s.peek())
    print("Pop (remove top):", s.pop())
    print("After popping, peek again:", s.peek())
    print("Is stack empty?", s.is_empty())

    print()

    
    infile = "stackinput.txt"
    outfile = "stackinput_reversed.txt"
    reverse_file(infile, outfile)
    print(f"Reversed contents saved to '{outfile}':\n")
    with open(outfile, "r", encoding="utf-8") as f:
        print(f.read(), end="")
