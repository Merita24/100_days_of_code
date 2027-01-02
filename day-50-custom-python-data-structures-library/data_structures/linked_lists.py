from data_structures.node import Node
class LinkedList:
    def __init__(self):
        self.head = None

    def append(self,value):
        new_node=Node(value)
        if not self.head:
            self.head=new_node
        else:
            current=self.head
            while current.next:
                current=current.next
            current.next=new_node

    def prepend(self,value):
        new_node=Node(value)
        new_node.next=self.head
        self.head=new_node


    def search(self,value):
        current=self.head
        while current:
            if current.value==value:
                return True
            current=current.next
        return False

    def delete(self,value):
        if not self.head:
            return
        if self.head.value==value:
            self.head=self.head.next
            return
        current=self.head
        while current.next:
            if current.next.value==value:
                current.next=current.next.next
                return
            current=current.next


    def display(self):
        current=self.head
        while current:
            print(current.value,end=" -> ")
            current=current.next
        print("None")
