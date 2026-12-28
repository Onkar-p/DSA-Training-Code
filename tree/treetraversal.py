
class Node:
    def __init__(self, data):
        self.data = data
        self.lchild = None
        self.rchild = None


def count(root):
    if root == None:
        return 0
    if root.lchild is None and root.rchild is None :
        return 1

    return  count(root.lchild) + count(root.rchild)


def inorder(root):
    if root:
        inorder(root.lchild)
        print(root.data, end=" ")
        inorder(root.rchild)


def preorder(root):
    if root:
        print(root.data, end=" ")
        preorder(root.lchild)
        preorder(root.rchild)


def postorder(root):
    if root:
        postorder(root.lchild)
        postorder(root.rchild)
        print(root.data, end=" ")


n1 = Node(1)

n1.lchild = Node(2)
n1.rchild = Node(3)

n1.lchild.lchild = Node(7)
n1.lchild.rchild = Node(5)

n1.rchild.lchild = Node(6)
n1.rchild.rchild = Node(7)

print("Inorder:")
inorder(n1)

print("\nPreorder:")
preorder(n1)

print("\nPostorder:")
postorder(n1)

print("\nTotal nodes:", count(n1))
