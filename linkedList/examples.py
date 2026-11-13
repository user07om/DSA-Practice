"""
ll = SinglyLinkedList([9, 8, 7, 6])
print(ll)
#ll.preappend(2)
#ll.append(2)
#ll.insert_at(4, 3)
ll.insert_at2(1, 0)
#ll.delete_at(2)
#ll.delete_at2(3)
#ll.delete_at2(0)
#ll.delete_val2(9)
#ll.delete_val(8)
print(ll.search(2))
print(ll)


kth_from_end, middle_node, reverse_ll, detect_cycle, start_node_of_cycle.
"""

from typing import Optional, Iterable

class ListNode:
    def __init__(self, data: int = 0, next: Optional["ListNode"] = None) -> Optional["ListNode"]:
        self.data = data
        self.next = next

    def __iter__(self):
        head = selfe
        while head:
            yield head.data
            head = head.next

    def __repr__(self):
        return f"{self.data}"


ll = ListNode(2)
l2 = ListNode(3)
l3 = ListNode(4)

ll.next = l2
l2.next = l3


def display(node):
    curr = node
    while curr:
        print(curr.data, end=" -> ")
        curr = curr.next

display(ll)
#PREAPPEND, APPEND, INSERT_AT, DELETE_AT, DELETE_VAL, SEARCH, REVERSE!
