class Node:
    def __init__(self, data):
        self.value = data
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None

    def insert_at_index(self, data, index):
        new_node = Node(data)
        if index == 0:
            if self.head:
                new_node.next = self.head
                self.head.prev = new_node
            self.head = new_node
            return True

        current = self.head
        count = 0
        while current and count < index:
            prev = current
            current = current.next
            count += 1

        if count == index:
            new_node.next = current
            new_node.prev = prev
            prev.next = new_node
            if current:
                current.prev = new_node
            return True
        else:
            return False

    def delete_value(self, value):
        current = self.head
        while current:
            if current.value == value:
                if current.prev:
                    current.prev.next = current.next
                else:  # deleting head
                    self.head = current.next
                if current.next:
                    current.next.prev = current.prev
                return True
            current = current.next
        return False

    def search(self, value):
        current = self.head
        index = 0
        while current:
            if current.value == value:
                return index
            current = current.next
            index += 1
        return -1

    def to_list(self):
        arr = []
        current = self.head
        while current:
            arr.append(current.value)
            current = current.next
        return arr

    def reverse(self):
        current = self.head
        new_head = None

        while current:
            current.prev, current.next = current.next, current.prev
            new_head = current
            current = current.prev

        self.head = new_head