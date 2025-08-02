"""
Singly linked list: insert at end, delete by value, traverse.
"""

class Node:
    """Single node for linked list."""
    def __init__(self, value):
        self.value = value
        self.next = None

class LinkedList:
    """Singly linked list."""
    def __init__(self):
        self.head = None

    def insert(self, value):
        """Insert at end."""
        new_node = Node(value)
        if not self.head:
            self.head = new_node
        else:
            curr = self.head
            while curr.next:
                curr = curr.next
            curr.next = new_node

    def delete(self, value):
        """Delete first node with given value."""
        curr, prev = self.head, None
        while curr:
            if curr.value == value:
                if prev:
                    prev.next = curr.next
                else:
                    self.head = curr.next
                return True
            prev, curr = curr, curr.next
        return False

    def traverse(self):
        """Return list of all node values."""
        vals, curr = [], self.head
        while curr:
            vals.append(curr.value)
            curr = curr.next
        return vals

# Uncomment for demo:
# if __name__ == "__main__":
#     ll = LinkedList()
#     ll.insert(1)
#     ll.insert(2)
#     print("List after insert:", ll.traverse())
#     ll.delete(1)
#     print("List after delete:", ll.traverse())
