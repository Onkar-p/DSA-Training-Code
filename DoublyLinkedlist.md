Doubly LinkedList 

def display(self):
    current = self.head

    if current is None:
        print("Empty")
        return

    while True:
        print(current.data, end=" -> ")
        current = current.next

        if current == self.head:
            break

    print("(Head)")