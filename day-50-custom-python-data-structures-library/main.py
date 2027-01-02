from data_structures.stack import Stack
from data_structures.queue import Queue
from data_structures.linked_lists import LinkedList

stack = Stack()

stack.push("A")
stack.push("B")
stack.push("C")

print(stack.peek())
print(stack.pop())
print(stack.peek())
print(stack.is_empty())


queue = Queue()

queue.enqueue("A")
queue.enqueue("B")
queue.enqueue("C")

print(queue.peek())
print(queue.dequeue())
print(queue.peek())
print(queue.is_empty())


linked_list = LinkedList()
linked_list.append("Python")
linked_list.append("Java")
linked_list.append("C++")

linked_list.display()

linked_list.prepend("JavaScript")
linked_list.display()

linked_list.delete("Java")
linked_list.display()

print(linked_list.search("Python"))
print(linked_list.search("Ruby"))