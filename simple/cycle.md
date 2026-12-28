for detecting cycle 

turtp

if fast == null or fast.next == none 

#Current = head 
#while Current != None and Current.next != None :
   # print(Current.data ,end="->")
    #Current= Current.next

    #if Current == head :



class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


def detectCycle(head):
    slow = head
    fast = head

    while fast is not None and fast.next is not None:

        slow = slow.next
        fast = fast.next.next

        if slow == fast:
            print("Cycle is detected")
            return

    print("Cycle is not detected")


# Creating nodes
n1 = Node(20)
n2 = Node(30)
n3 = Node(40)
n4 = Node(50)

# Connecting nodes
n1.next = n2
n2.next = n3
n3.next = n4
n4.next = n1  # Creating cycle

head = n1

# Detect cycle
detectCycle(head)