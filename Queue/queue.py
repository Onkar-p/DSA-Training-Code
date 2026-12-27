queue = []
front = -1
rear = -1

size = int(input("Enter Queue Size: "))



def enqueue():
    global front, rear

    if rear == size - 1:
        print("Queue is Full")

    else:
        value = int(input("Enter Element: "))

        if front == -1:
            front = 0

        rear += 1
        queue.append(value)

        print("Element Inserted Successfully")



def dequeue():
    global front, rear, queue

    if front == -1:
        print("Queue is Empty")

    else:
        print("Deleted Element:", queue[front])

        front += 1

        if front > rear:
            front = -1
            rear = -1
            queue = []


def isempty():

    if front == -1:
        print("Queue is Empty")
    else:
        print("Queue is Not Empty")



def isfull():

    if rear == size - 1:
        print("Queue is Full")
    else:
        print("Queue is Not Full")



def display():

    if front == -1:
        print("Queue is Empty")

    else:
        print("Queue Elements:")

        for i in range(front, rear + 1):
            print(queue[i], end=" ")

        print()



def peek():

    if front == -1:
        print("Queue is Empty")
    else:
        print("Front Element:", queue[front])



def main():

    while True:

        print("\n----- QUEUE OPERATIONS -----")
        print("1. Enqueue")
        print("2. Dequeue")
        print("3. IsEmpty")
        print("4. IsFull")
        print("5. Display")
        print("6. Peek")
        print("7. Exit")

        choice = int(input("Enter Your Choice: "))

        match choice:

            case 1:
                enqueue()

            case 2:
                dequeue()

            case 3:
                isempty()

            case 4:
                isfull()

            case 5:
                display()

            case 6:
                peek()

            case 7:
                print("Program Terminated")
                break

            case _:
                print("Invalid Choice")


main()