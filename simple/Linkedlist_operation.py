class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    # Insert at Beginning
    def insert_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    # Insert at End
    def insert_end(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        temp = self.head

        while temp.next is not None:
            temp = temp.next

        temp.next = new_node

    # Insert at Specific Position (1-based)
    def insert_position(self, data, pos):
        new_node = Node(data)

        if pos < 1:
            print("Invalid Position")
            return

        if pos == 1:
            new_node.next = self.head
            self.head = new_node
            return

        temp = self.head

        for i in range(pos - 2):
            if temp is None:
                print("Invalid Position")
                return
            temp = temp.next

        if temp is None:
            print("Invalid Position")
            return

        new_node.next = temp.next
        temp.next = new_node

    # Display
    def display(self):
        if self.head is None:
            print("Linked List is Empty")
            return

        temp = self.head

        while temp is not None:
            print(temp.data, end=" -> ")
            temp = temp.next

        print("None")

    # Search
    def search(self, key):
        temp = self.head
        pos = 1

        while temp is not None:
            if temp.data == key:
                print("Element Found at Position:", pos)
                return

            temp = temp.next
            pos += 1

        print("Element Not Found")

    # Delete from Beginning
    def delete_beginning(self):
        if self.head is None:
            print("Linked List is Empty")
            return

        self.head = self.head.next

    # Delete from End
    def delete_end(self):
        if self.head is None:
            print("Linked List is Empty")
            return

        if self.head.next is None:
            self.head = None
            return

        temp = self.head

        while temp.next.next is not None:
            temp = temp.next

        temp.next = None

    # Delete from Specific Position
    def delete_position(self, pos):
        if self.head is None:
            print("Linked List is Empty")
            return

        if pos < 1:
            print("Invalid Position")
            return

        if pos == 1:
            self.head = self.head.next
            return

        temp = self.head

        for i in range(pos - 2):
            if temp is None:
                print("Invalid Position")
                return
            temp = temp.next

        if temp is None or temp.next is None:
            print("Invalid Position")
            return

        temp.next = temp.next.next

    # Reverse
    def reverse(self):
        prev = None
        curr = self.head

        while curr is not None:
            next_node = curr.next
            curr.next = prev

            prev = curr
            curr = next_node

        self.head = prev


ll = LinkedList()

while True:

    print("\n1. Insert at Beginning")
    print("2. Insert at End")
    print("3. Insert at Position")
    print("4. Display")
    print("5. Search")
    print("6. Delete from Beginning")
    print("7. Delete from End")
    print("8. Delete from Position")
    print("9. Reverse")
    print("10. Exit")

    choice = int(input("Enter Choice: "))

    match choice:

        case 1:
            data = int(input("Enter Data: "))
            ll.insert_beginning(data)

        case 2:
            data = int(input("Enter Data: "))
            ll.insert_end(data)

        case 3:
            data = int(input("Enter Data: "))
            pos = int(input("Enter Position: "))
            ll.insert_position(data, pos)

        case 4:
            ll.display()

        case 5:
            key = int(input("Enter Element to Search: "))
            ll.search(key)

        case 6:
            ll.delete_beginning()

        case 7:
            ll.delete_end()

        case 8:
            pos = int(input("Enter Position: "))
            ll.delete_position(pos)

        case 9:
            ll.reverse()
            print("Linked List Reversed Successfully")

        case 10:
            print("Program Exited")
            break

        case _:
            print("Invalid Choice")