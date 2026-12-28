class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


def reverse(head):
    curr = head
    prev = None

    while curr != None:
        nextNode = curr.next
        curr.next = prev

        prev = curr
        curr = nextNode

    return prev


def printList(node):
    while node != None:
        print(node.data, end="")

        if node.next !=  None:
            print(" -> ", end="")

        node = node.next

    print()


if __name__ == "__main__":
    head = Node(1)
    head.next = Node(2)
    head.next.next = Node(3)
    head.next.next.next = Node(4)

    head = reverse(head)
    printList(head)