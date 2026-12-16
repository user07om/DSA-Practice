class DoublyList:
    def __init__(self, val: int = 0):
        self.val = val
        self.prev = None
        self.next = None


d1 = DoublyList(2)
d2 = DoublyList(3)
d3 = DoublyList(4)


d1.next = d2
d2.prev = d1
d2.next = d3
d3.prev = d2

head = d1
tail = d3

#append at last.
def append(head, tail, val):
    #newnode:
    newnode = DoublyList(val)

    if not head:
        head = tail = newnode
    else:
        tail.next = newnode
        newnode.prev = tail
        tail = newnode

    return tail


def preappend(head, val):
    newnode = DoublyList(val)
    if not head:
        head = newnode
    else:
        head.prev = newnode
        newnode.next = head
        head = newnode
    
    return head


def insert_at(head, pos, val):
    newnode = DoublyList(val)
    if pos == 0:
        if not head:
            head = newnode
        else:
            head.prev = newnode
            newnode.next = head
            head = newnode
    else:
        curr = head
        for _ in range(pos-2):
            curr = curr.next

        newnode.next = curr.next
        newnode.prev = curr

        if curr.next:
            curr.next.prev = newnode

        curr.next = newnode







def display(head):
    curr = head
    while curr:
        print(curr.val, end=" -> ")
        curr = curr.next


def display_rev(tail):
    curr = tail
    while curr:
        print(curr.val, end=" <- ")
        curr = curr.prev

tail = append(head, tail, 5)
head = preappend(head, 1)
insert_at(head, 0, 0)
display(head)
print()
print()
#display_rev(tail)
