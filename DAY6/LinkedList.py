class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class LinkedList:
    def __init__(self):
        self.head=None

linkedlist=LinkedList()

linkedlist.head=Node(10)
second =Node(20)
third=Node(30)
fourth=Node(40)

#connecting the nodes
linkedlist.head.next=second
second.next=third
third.next=fourth
#displaying the linked list
while linkedlist.head is not None:
    print(linkedlist.head.data,"|",linkedlist.head.next,"->",end="")
    linkedlist.head=linkedlist.head.next    