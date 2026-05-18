class Node:
    def __init__(self,data):
        self.data=data
        self.next=None

#-------------------------------------------------------------------------------------#
        
class LinkedList:
    def __init__(self):
        self.head=None
        self.tail=None
        
    def addNode(self,value):
        self.node =Node(value)
        if self.head is None:
            self.head=self.node
            self.tail=self.node
        else:
            self.tail.next=self.node
            self.tail=self.node

    def display(self):
        while self.head is not None:
            print(self.head.data,"|",self.head.next,"->",end="")
            self.head=self.head.next
        print()

    def addNodeBeginning(self,value):
        self.node =Node(value)
        if self.head is None:
            self.head=self.node
            self.tail=self.node
        else:
            self.node.next=self.head
            self.head=self.node

#-------------------------------------------------------------------------------------#


if __name__=="__main__":
    object =LinkedList()
    #Menu driven Options
    while True:
        print("1. Add Node Linkedlist :")
        print("2. Add Node in the Beginning :")
        print("3. Add Node in the Between:")
        print("4. Add Node in the End :")
        print("5. Display Linkedlist :")
        print("6. Exit :")
        ch = int(input("Enter your choice :"))
        if ch==1:
            value=int(input("Enter the value :"))
            object.addNode(value)
            print("Node added successfully")
        elif ch==2:
            print("Adding Node in the Beginning :")
            value=int(input("Enter the value :"))
            object.addNodeBeginning(value)
            print("Node added successfully")
        elif ch==5:
            object.display()
            print('Node is displayed:')

