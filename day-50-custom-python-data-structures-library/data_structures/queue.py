class Queue:
    def __init__(self):
        self._items=[]


    def is_empty(self):
        return len(self._items)==0


    def enqueue(self,item):
        self._items.append(item)
        return item

    def dequeue(self):
        if self.is_empty():
            raise IndexError("Queue is empty. Cannot dequeue.")
        else:
            item=self._items.pop(0)
            return item

    def peek(self):
        if self.is_empty():
            raise IndexError("Queue is empty. Cannot peek.")
        else:
            item=self._items[0]
            return item

        