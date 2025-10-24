class Node:
    def __init__(self, data, next= None):
        self.data = data
        self.next = next

    def __repr__(self):
        return f"{self.__class__.__name__}(data={self.data}, next={self.next})"
    
class SinglyLinkedList:
    def __init__(self, node=None):
        self.head = node

    def _lenOfLinkedList(self):
        if not self.head:
            print("The linked list is empty...")
            return 0
        
        count = 0
        temp = self.head
        while temp is not None:
            count += 1
            temp = temp.next  
        return count

    def lenOfLinkedList(self):
        print("The length of the linked list is ...")
        return self._lenOfLinkedList()

    def isEmptyLinkedList(self):
        """Check if linked list is empty"""
        return True if self._lenOfLinkedList()==0 else False

    def insertNodeAtBeginning(self, value):
        if not self.head:
            self.head = Node(value)
            
        newNode= Node(value)
        newNode.next = self.head
        self.head = newNode

    def insertNodeAtEnd(self, value):
        if not self.head:
            self.head = Node(value)

        temp = self.head
        count = 0
        newNode = Node(value)
        while temp.next:
            temp = temp.next
        temp.next = newNode
        newNode.next = None

    def insertNodeAtPosition(self, value, position):
        assert type(position)==int, "Data type of position must be integer."
        assert position > 0, "position value must be positive integer."
        if not self.head:
            self.head = Node(value)

        n = self.lenOfLinkedList()
        if position == 1:
            return self.insertNodeAtBeginning(value)
        elif position == n:
            return self.insertNodeAtEnd(value)
        elif position >=2 and position < self.lenOfLinkedList():
            count = 0
            temp = self.head
            newNode = Node(value)
            prePosition = position - 2
            while temp and (count < prePosition):   
                count += 1
                temp= temp.next
            newNode.next = temp.next.next
            temp.next = newNode
        else:
            pass
       
    def deleteNodeAtPosition(self, position):
        assert type(position)==int, "Data type of position must be integer."
        assert position > 0, "position value must be positive integer."
        assert position <= self.lenOfLinkedList(), "Position value cannot be greater than the length of the linked list"
        
        if not self.head:
            print("The linked list is empty. No node to delete")
            return 
        temp=self.head
        if position == 1:
            temp = self.head.next
            self.head = temp
        else:
            count = 0
            prePosition = position - 2
            while temp and (count < prePosition):   
                count += 1
                temp= temp.next
            temp.next = temp.next.next

    def findMaxNodeElement(self):
        if not self.head:
            print("The linked list is empty.")
            return 
        temp = self.head
        maxElement = self.head.data
        while temp:
            if temp.data > maxElement:
                maxElement = temp.data
            temp = temp.next
        print("Computing the maximum element in the linked list...")
        return maxElement
    
    def findMinNodeElement(self):
        if not self.head:
            print("The linked list is empty.")
            return 
        temp = self.head
        minElement = self.head.data
        while temp:
            if temp.data < minElement:
                minElement = temp.data
            temp = temp.next
        print("Computing the minimum element in the linked list...")
        return minElement
    
    def reverseLinkedList(self):
        print("Reverse linked list...")
        if not self.head:
            print("The linked list is empty.")
            return 
        cur = self.head
        prev = None
        q = []
        while cur:
            temp = cur.next
            cur.next = prev
            prev = cur
            cur = temp
            q.append(prev.data)
        #qs = [str(e) for e in q]
        #print("--->".join(qs))
        self.head = prev
    
    def printSinglyLinkedList(self):
        if not self.head:
            print("The linked list is empty...")
            return
        temp = self.head
        linkedListElements = []
        while temp:
            linkedListElements.append(temp.data)
            temp = temp.next
        results = [str(e) for e in linkedListElements]
        print("--->".join(results))
    
if __name__ == "__main__":
    myNode = Node(85)
    print(repr(myNode))
    mySinglyLinkedList = SinglyLinkedList(myNode)
    mySinglyLinkedList.insertNodeAtBeginning(120)
    mySinglyLinkedList.insertNodeAtBeginning(185)
    mySinglyLinkedList.insertNodeAtBeginning(96)
    mySinglyLinkedList.insertNodeAtEnd(-89)
    mySinglyLinkedList.insertNodeAtEnd(453)
    mySinglyLinkedList.insertNodeAtEnd(47)
    print(mySinglyLinkedList.lenOfLinkedList())
    mySinglyLinkedList.printSinglyLinkedList()
    print(mySinglyLinkedList.findMaxNodeElement())
    print(mySinglyLinkedList.findMinNodeElement())
    mySinglyLinkedList.insertNodeAtPosition(1500, 3)
    mySinglyLinkedList.insertNodeAtPosition(2800, 5)
    mySinglyLinkedList.printSinglyLinkedList()
    print("Deleting node1...")
    mySinglyLinkedList.deleteNodeAtPosition(1)
    mySinglyLinkedList.printSinglyLinkedList()
    mySinglyLinkedList.deleteNodeAtPosition(6)
    mySinglyLinkedList.printSinglyLinkedList()
    mySinglyLinkedList.deleteNodeAtPosition(3)
    mySinglyLinkedList.printSinglyLinkedList()
    mySinglyLinkedList.reverseLinkedList()
    mySinglyLinkedList.printSinglyLinkedList()
    

