class Node:
    def __init__(self, data, parent=None):
        self.data = data
        self.left_node = None
        self.right_node = None
        self.parent = parent


class BST:
    def __init__(self):
        self.root = None

    def insert(self, data):
        if self.root is None:
            self.root = Node(data)
        else:
            self.insert_node(data, self.root)

    def insert_node(self, data, node):
        if data == node.data:
            return
        if data < node.data:
            if node.left_node is None:
                node.left_node = Node(data, parent=node)
            else:
                self.insert_node(data, node.left_node)
        else:
            if node.right_node is None:
                node.right_node = Node(data, parent=node)
            else:
                self.insert_node(data, node.right_node)

    def get_min(self):
        if self.root is None:
            return None
        return self.get_min_value(self.root).data

    def get_min_value(self, node):
        current = node
        while current.left_node is not None:
            current = current.left_node
        return current

    def get_max(self):
        if self.root is None:
            return None
        return self.get_max_value(self.root).data

    def get_max_value(self, node):
        current = node
        while current.right_node is not None:
            current = current.right_node
        return current

    def traverse_in_order(self, node):
        if node is None:
            return
        self.traverse_in_order(node.left_node)
        print(node.data, end=" ")
        self.traverse_in_order(node.right_node)

    def remove(self, data):
        if self.root is not None:
            self.root = self.remove_node(data, self.root)
            if self.root is not None:
                self.root.parent = None

    def remove_node(self, data, node):
        if node is None:
            return None
        if data < node.data:
            node.left_node = self.remove_node(data, node.left_node)
            if node.left_node is not None:
                node.left_node.parent = node
        elif data > node.data:
            node.right_node = self.remove_node(data, node.right_node)
            if node.right_node is not None:
                node.right_node.parent = node
        else:
            if node.left_node is None and node.right_node is None:
                return None
            elif node.left_node is None:
                child = node.right_node
                child.parent = node.parent
                return child
            elif node.right_node is None:
                child = node.left_node
                child.parent = node.parent
                return child
            else:
                pred = self.get_predecessor(node)
                node.data = pred.data
                node.left_node = self.remove_node(pred.data, node.left_node)
                if node.left_node is not None:
                    node.left_node.parent = node
        return node

    def get_predecessor(self, node):
        if node.left_node is None:
            return None
        return self.get_max_value(node.left_node)


if __name__ == "__main__":
    bst = BST()
    bst.insert(10)
    bst.insert(5)
    bst.insert(8)
    bst.insert(12)
    bst.insert(-5)
    bst.insert(44)
    bst.insert(-12)
    bst.insert(19)
    bst.insert(22)
    bst.remove(10)
    bst.traverse_in_order(bst.root)
    print()
