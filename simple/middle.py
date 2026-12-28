
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def insert(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        temp = self.head

        while temp.next != None:
            temp = temp.next

        temp.next = new_node

    def find_middle(self):
        slow = self.head
        fast = self.head

        if self.head is None:
            print("Linked List is Empty")
            return

        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next

        print("Middle Element:", slow.data)



ll = LinkedList()

n = int(input("Enter number of nodes: "))

for i in range(n):
    data = int(input())
    ll.insert(data)

ll.find_middle()
