# create Nodes
# create linkedlist
# add nodes to linkedlist
# Print linkedlist

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class Linkedlist:
    def __init__(self):
        self.head = None
        
    def insert(self, newNode):
        if self.head is None:
            self.head = newNode
        else:
            temp = self.head
            while True:
                if temp.next is None:
                    break
                temp = temp.next
            temp.next = newNode
            
    def printList(self):
        temp = self.head
        while temp is not None:
            print(temp.data)
            temp = temp.next

linkedList = Linkedlist()

firstNode = Node("Rudalph")
linkedList.insert(firstNode)

secondNode = Node("Gonsalves")
linkedList.insert(secondNode)

thirdNode = Node("Shruti")
linkedList.insert(thirdNode)

fourthNode = Node("Patil")
linkedList.insert(fourthNode)

linkedList.printList()



#-----------------------
'''Reverse Linkedlist'''
#-----------------------


def reverse_linkedlist(head):
    prev = None
    curr = head
    
    while curr:
        next_node = curr.next
        
        curr.next = prev
        
        prev = curr
        curr = next_node
        
    return prev

linkedList.head = reverse_linkedlist(firstNode)
linkedList.printList()

def reverse_linkedlist_recursive(head):

    if head is None or head.next is None:
        return head

    new_head = reverse_linkedlist_recursive(head.next)

    head.next.next = head
    head.next = None

    return new_head
        

