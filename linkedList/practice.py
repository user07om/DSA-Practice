class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def add_end(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            return
        
        curr = self.head
        while curr.next:
            curr = curr.next
        curr.next = new_node


    def add_end_alt(self, value): #this uses self.tail to clear out the extra complexity.
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node


    def insert_first(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            return
        
        new_node.next = self.head
        self.head = new_node


    def insert_pos(self, val, pos):  #0 based numbering.
        new_node = Node(val)
        if pos == 0:
            self.head = new_node
            return

        curr = self.head
        for _ in range(pos-1):
            curr = curr.next

        new_node.next = curr.next
        curr.next = new_node

    def delete_first(self):
        if self.head is None:
            return

        self.head = self.head.next
        return prev

    def delete_pos(self, pos):
        if self.head is None:
            return

        prev = self.head

        for _ in range(pos-1):
            if not prev.next:
                return self.head

            prev = prev.next

        if prev.next:
            prev.next = prev.next.next

        return prev

    
    def delete_end(self):
        prev = self.head
        crr = prev.next

        while crr.next:
            prev = crr
            crr = crr.next

        prev.next = None


    def delete_val(self, val):
        if prev.data == val:
            self.head = self.head.next
            return


        prev = self.head
        crr = prev.next


        while crr.next:
            if crr.data == val:
                break
            prev = crr
            crr = crr.next

        prev.next = crr.next
        #crr = None

    def reverse(self):
        prev = None
        curr = self.head
        while curr:
            next_ = curr.next
            curr.next = prev
            prev = curr
            curr = next_

        self.head = prev

        return prev
        
    def display(self):
        curr = self.head
        while curr:
            print(curr.data, end=" -> ")
            curr = curr.next

        return


ll = LinkedList()
ll.add_end(2)
ll.add_end(3)
ll.add_end(5)
ll.insert_first(1)
ll.insert_pos(4, 3)
#ll.delete_first()
#ll.delete_pos(2)
#ll.delete_end()
#ll.delete_val(1)
ll.reverse()
ll.display()



    


