class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


def detectCycle(head):
    slow = head
    fast = head

    while fast != None and fast.next != None:

        slow = slow.next
        fast = fast.next.next

        if slow == fast:
            print("Cycle is detected")
            return

    print("Cycle is not detected")



n1 = Node(20)
n2 = Node(30)
n3 = Node(40)
n4 = Node(50)

n1.next = n2
n2.next = n3
n3.next = n4
n4.next = None 

head = n1


detectCycle(head)