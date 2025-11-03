from BTree import BTree,Node

class AVLNode(Node):
    def __init__(self, value):
        super().__init__(value)
        self.height = 1

class AVLTree(BTree):
    def __init__(self):
        super().__init__()
    

    #ÚTEIS
    def getHeight(self,node):
        if node is None:
            return 0
        return node.height
    
    def getBalanceFactor(self,node):
        if node is None:
            return 0
        
        return self.getHeight(node.right) - self.getHeight(node.left)
    
    def preOrder(self,node):
        if node:
            print(f"Valor: {node.info}, Altura: {node.height}, FB: {self.getBalanceFactor(node)}")
            self.preOrder(node.left)

            self.preOrder(node.right)
    
    #ÚTEIS

    #ROTAÇÃO
    
    def rightRotate(self,p):
        q = p.left
        temp = q.right
        q.right = p
        p.left = temp
        p.height = 1 + max(self.getHeight(p.left), self.getHeight(p.right))
        q.height = 1 + max(self.getHeight(q.left), self.getHeight(q.right))

        return q

    def leftRotate(self,p):
        q = p.right
        temp = q.left
        q.left = p
        p.right = temp
        p.height = 1 + max(self.getHeight(p.left), self.getHeight(p.right))
        q.height = 1 + max(self.getHeight(q.left), self.getHeight(q.right))

        return q
    #ROTAÇÃO


    def _insert(self, node, value):
        node = super()._insert(node, value)

        node.height= 1 + max(self.getHeight(node.left),self.getHeight(node.right))

        balance = self.getBalanceFactor(node)

        if balance < -1 and self.getBalanceFactor(node.left) < 0:
            return self.rightRotate(node)

        if balance > 1 and self.getBalanceFactor(node.right) > 0:
            print("esquerda")   
            return self.leftRotate(node)
        
        if balance < -1 and self.getBalanceFactor(node.left) > 0:
            node.left = self.leftRotate(node.left)
            return self.rightRotate(node)
        
        if balance > 1 and self.getBalanceFactor(node.right) < 0:
            print("direita - ESQUERDA")
            node.right = self.rightRotate(node.right)
            return self.leftRotate(node)
        
        return node

    def _remove(self, node, value):
        node = super()._remove(node, value)

        if node is None:
            return None

        node.height = 1 + max(self.getHeight(node.left),self.getHeight(node.right))

        balance = self.getBalanceFactor(node)

        if balance < -1 and self.getBalanceFactor(node.left) < 0:
            return self.rightRotate(node)

        if balance > 1 and self.getBalanceFactor(node.right) > 0:
            print("esquerda")   
            return self.leftRotate(node)
        
        if balance < -1 and self.getBalanceFactor(node.left) > 0:
            node.left = self.leftRotate(node.left)
            return self.rightRotate(node)
        
        if balance > 1 and self.getBalanceFactor(node.right) < 0:
            print("direita - ESQUERDA")
            node.right = self.rightRotate(node.right)
            return self.leftRotate(node)
        
        return node


        

