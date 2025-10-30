class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def add_last(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def print_linked_list(self):
        if self.head is None:
            print("List is empty")
            return
        node = self.head
        while node:
            print(node.data, end=" -> " if node.next else "")
            node = node.next
        print()

    def reverse(self):
        prev = None
        current = self.head
        while current:
            nxt = current.next
            current.next = prev
            prev = current
            current = nxt
        self.head = prev

def linkedList():
    ll = LinkedList()
    ll.add_last(9)
    ll.add_last(5)
    ll.add_last(8)
    ll.add_last(7)
    ll.add_last(10)

    print("Original Linked List:")
    ll.print_linked_list()

    ll.reverse()
    print("Reversed Linked List:")
    ll.print_linked_list()

if __name__ == "__main__":
    linkedList()
