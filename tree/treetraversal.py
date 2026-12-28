class Node:
    def __init__(self, data):
        self.data = data
        self.lchild = None
        self.rchild = None


def inorder(root):
    if root:
        inorder(root.lchild)
        print(root.data, end=" ")
        inorder(root.rchild)

def preorder(root):
    if root :
        print(root.data,end=" ")
        preorder(root.lchild)
        preorder(root.rchild)

def postorder(root):
    if root:
        preorder(root.lchild)
        preorder(root.rchild)
        print(root.data , end=" ")

n1 = Node("a")

n1.lchild = Node("b")
n1.rchild = Node("c")

n1.lchild.lchild = Node("d")
n1.lchild.rchild = Node("e")

n1.rchild.lchild = Node("f")
n1.rchild.rchild = Node("g")

n1.lchild.lchild.lchild = Node("h")

n1.lchild.rchild.rchild = Node("i")

n1.rchild.rchild.rchild = Node("j")

n1.rchild.rchild.rchild.lchild = Node("k")

print("Inorder ")
inorder(n1)

print("\n preorder \n")
preorder(n1)

print("\n postoder \n ")
postorder(n1)