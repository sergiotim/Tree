class Node:
    def __init__(self,value):
        self.info = value
        self.left = self.right = None

class BTree:
    def __init__(self):
        self.root = None


    def _search(self,node, value):
        if node is None:
            return None
        
        if value == node.info:
            return node
        elif value < node.info:
            return self._search(node.left,value)
        else:
            return self._search(node.right,value)
        
        
    def _insert(self, node, value):

        if node is None:
            return Node(value)
        if value < node.info:
            node.left = self._insert(node.left, value)
        elif value > node.info:
            node.right = self._insert(node.right, value)
        return node 
    
    def _remove(self,node,value):
        if node is None:
            return None
        
        if value < node.info:
            node.left = self._remove(node.left,value)
        elif value > node.info:
            node.right = self._remove(node.right,value)
        else:
            if node.left is None:
                temp = node.right
                return temp
            elif node.right is None:
                temp = node.left
                return temp
            
            temp = self.getMinNode(node.right)
            node.info = temp.info
            node.right = self._remove(node.right,temp.info)

        return node

    def getMinNode(self,node):
        if node is None or node.left is None:
            return node
        return self.getMinNode(node.left)

    def search(self,value):
        return self._search(self.root,value)

    def insert(self, value):
        self.root = self._insert(self.root, value)

    
    def remove(self,value):
        self.root = self._remove(self.root,value)
