class Node:
    def __init__(self, data, prevPointer=None, nextPointer= None):
        self.data = data
        self.nextPointer = nextPointer
        self.prevPointer = prevPointer

    def __repr__(self):
        return f"{self.__class__.__name__}(data={self.data}, prevPointer={self.prevPointer}, nextPointer={self.nextPointer})"
    
class DoublyLinkedList:
    def __init__(self, node=None):
        self.head = node
        self.tail = node

    def _lenOfLinkedList(self):
        if not self.head:
            print("The linked list is empty...")
            return 0
        
        count = 0
        temp = self.head
        while temp is not None:
            count += 1
            temp = temp.nextPointer  
        return count

    def lenOfLinkedList(self):
        print("The length of the linked list is ...")
        return self._lenOfLinkedList()

    def isEmptyLinkedList(self):
        """Check if linked list is empty"""
        return True if self._lenOfLinkedList()==0 or self.head is None else False

    def insertNodeAtBeginning(self, value):
        newNode= Node(value)
        if not self.head:
            self.head = newNode    
        newNode.nextPointer = self.head
        self.head.prevPointer = newNode
        self.head = newNode

    def insertNodeAtEnd(self, value):
        if not self.head:
            self.head = Node(value)

        temp = self.head
        count = 0
        newNode = Node(value)
        while temp.nextPointer:
            temp = temp.nextPointer
        temp.nextPointer = newNode
        newNode.prevPointer = temp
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
                temp = temp.nextPointer
            newNode.nextPointer = temp.nextPointer.nextPointer
            temp.nextPointer = newNode
            temp.nextPointer.nextPointer.prevPointer = newNode
            newNode.prevPointer = temp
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
            temp = temp.nextPointer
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
            temp = temp.nextPointer
        print("Computing the minimum element in the linked list...")
        return minElement
    
    def printDoublyLinkedList(self):
        if not self.head:
            print("The linked list is empty...")
            return
        if self.head:
            linkedListElements, temp = [], self.head
            while temp:
                linkedListElements.append(temp.data)
                temp=temp.nextPointer
            results = [str(e) for e in linkedListElements]
            print("<--->".join(results))
    
if __name__ == "__main__":
    myNode = Node(85)
    print(repr(myNode))
    myDoublyLinkedList = DoublyLinkedList(myNode)
    myDoublyLinkedList.insertNodeAtBeginning(120)
    myDoublyLinkedList.insertNodeAtBeginning(185)
    myDoublyLinkedList.insertNodeAtBeginning(96)
    #myDoublyLinkedList.printDoublyLinkedList()
    myDoublyLinkedList.insertNodeAtEnd(-89)
    myDoublyLinkedList.insertNodeAtEnd(453)
    myDoublyLinkedList.insertNodeAtEnd(47)
    print(myDoublyLinkedList.lenOfLinkedList())
    myDoublyLinkedList.printDoublyLinkedList()
    print(myDoublyLinkedList.findMaxNodeElement())
    print(myDoublyLinkedList.findMinNodeElement())
    myDoublyLinkedList.insertNodeAtPosition(1500, 3)
    myDoublyLinkedList.insertNodeAtPosition(2800, 5)
    myDoublyLinkedList.printDoublyLinkedList()
    # print("Deleting node1...")
    # mySinglyLinkedList.deleteNodeAtPosition(1)
    # mySinglyLinkedList.printSinglyLinkedList()
    # mySinglyLinkedList.deleteNodeAtPosition(6)
    # mySinglyLinkedList.printSinglyLinkedList()
    # mySinglyLinkedList.deleteNodeAtPosition(3)
    # mySinglyLinkedList.printSinglyLinkedList()
    

