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

    def delete_node(self, data):
        if self.head is None:
            return
        if self.head.data == data:
            self.head = self.head.next
            return
        cur = self.head
        while cur.next:
            if cur.next.data == data:
                cur.next = cur.next.next
                return
            cur = cur.next

    def delete_first_node(self):
        if self.head:
            self.head = self.head.next

    def delete_last_node(self):
        if self.head is None:
            return
        if self.head.next is None:
            self.head = None
            return
        cur = self.head
        while cur.next.next:
            cur = cur.next
        cur.next = None

    def delete_at_index(self, index):
        if self.head is None:
            return
        if index == 0:
            self.head = self.head.next
            return
        cur = self.head
        i = 0
        while cur.next and i < index - 1:
            cur = cur.next
            i += 1
        if cur.next:
            cur.next = cur.next.next

def linkedList():
    ll = LinkedList()
    # Build the list: 9 -> 5 -> 8 -> 7 -> 10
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

    print("\nAfter deleting first node:")
    ll.delete_first_node()
    ll.print_linked_list()

    print("\nAfter deleting last node:")
    ll.delete_last_node()
    ll.print_linked_list()

    print("\nAfter deleting node with value 8:")
    ll.delete_node(8)
    ll.print_linked_list()

    print("\nAfter deleting node at index 1:")
    ll.delete_at_index(1)
    ll.print_linked_list()

if __name__ == "__main__":
    linkedList()
