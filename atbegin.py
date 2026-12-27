class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class SinglyLinkedList:
    def __init__(self):
        self.head = None

    def isempty(self):
        if self.head == None :
            print("linkedlist is Empty ")

    def count_nodes(self):
        count = 0
        current = self.head

        while current:
            count = count + 1
            current = current.next

        print("Total number of nodes:", count)



    def insert_at_beginning(self, data):
        
        new_node = Node(data)
        new_node.next = new_node
        self.head = new_node

    def display(self):
        current = self.head

        while current:
             print(current.data, end=" -> ")
             current = current.next

    print("None")

            



    def search(self, x):
        position  = 1 
        p = self.head
        while p != None:
            if p.data == x :
                print("Element found")

    
    def reverse(head):
        curr = head
        prev = None

        while curr != None:
            nextNode = curr.next
            curr.next = prev

            prev = curr
            curr = nextNode

        return prev


ll = SinglyLinkedList()

ll.insert_at_beginning(10)
ll.insert_at_beginning(20)
ll.insert_at_beginning(30)

ll.display()
ll.count_nodes()
print("Reverse Linkedlist " )
ll.reverse()

