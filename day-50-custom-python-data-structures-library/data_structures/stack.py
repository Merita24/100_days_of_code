class Stack:
    def __init__(self):
        self._items=[]


    def is_empty(self):
        return len(self._items)==0
    
    def push(self,item):
        self._items.append(item)
        return f"Item {item} pushed to stack."

    def pop(self):
        if self.is_empty():
            raise IndexError("Stack is empty. Cannot pop.")
        else:
            item=self._items.pop()
            return item

    def peek(self):
        if self.is_empty():
            raise IndexError("Stack is empty. Cannot peek.")
        else:
            item=self._items[-1]
            return item

    