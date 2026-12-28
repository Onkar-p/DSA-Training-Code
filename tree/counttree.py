from treetraversal import preorder,postorder,inorder , count 
from treetraversal import * 

n1 = Node(1)

n1.lchild = Node(2)
n1.rchild = Node(3)

n1.lchild.lchild = Node(7)

n1.rchild.lchild = Node(4)
n1.rchild.lchild.rchild = Node(5)
n1.rchild.lchild.rchild.rchild = Node(6)



print("Inorder Traversal:")
inorder(n1)

print("\nPreorder Traversal:")
preorder(n1)

print("\nPostorder Traversal:")
postorder(n1)

print("\nLeaf Node Count:", count(n1))