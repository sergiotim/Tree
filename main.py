from AVLTree import AVLTree

tree = AVLTree()

tree.insert(50)
tree.insert(30)
tree.insert(70)
tree.insert(60)
tree.insert(80)
tree.insert(55)
tree.insert(65)


tree.preOrder(tree.root)
print(50*"-")
tree.remove(50)
tree.preOrder(tree.root)
