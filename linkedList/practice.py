from __future__ import annotations
from typing import Optional, Iterable

class ListNode:
    def __init__(self, val: int = -1, next: Optional["ListNode"] = None):
        self.val = val
        self.next = None

    def __repr__(self) -> str:
        return f"ListNode({self.val})"


def build_list(arr: list[int]) -> Optional[ListNode]:
    head = ListNode() 
    curr = head
    for x in arr:
        curr.next = ListNode(x)
        curr = curr.next

    return head.next


def to_list(head: Optional[ListNode]) -> list[int]:
    #this only apply to singly linked list!
    seen = set()
    curr = head
    while curr:
        if curr.val in seen:
            break
        seen.add(curr.val)
        curr = curr.next

    return list(seen)

def display(head: Optional[ListNode]) -> None:
    print(' -> '.join(map(str, to_list(head))))

class SinglyLinkedList:
    def __init__(self, values: Iterable[int] = ()):
        self.head = build_list(values)

    #dunder functions -> iter, len, repr
    def __len__(self):
        cnt = 0
        node = self.head
        while node:
            cnt += 1
            node = node.next

        return cnt
    
    def __iter__(self):
        node = self.head
        while node:
            yield node.val
            node = node.next


    def __repr__(self):
        return " -> ".join(map(str, self)) or "None"

    #PREAPPEND, APPEND, INSERT_AT, DELETE_AT, DELETE_VAL, SEARCH, REVERSE!

    def preappend(self, num: int) -> Optional[ListNode]:
        new_node: Optional[ListNode] = ListNode(num)
        if self.head is None:
            self.head = new_node
            return

        new_node.next = self.head
        self.head = new_node
        return

        


    def append(self, num: int) -> Optional[ListNode]:
        if not self.head:
            self.head = ListNode(num)
        tail = self.head
        while tail.next:
            tail = tail.next

        tail.next = ListNode(num)
        return tail.val

    def insert_at(self, num: int, pos: int) -> Optional[ListNode]:
        new_node: Optional[ListNode] = ListNode(num) 
        if self.head is None:
            self.head = new_node
            return

        tail = self.head
        cnt = 0
        if pos == cnt:
            new_node.next = self.head
            self.head = new_node
            return

        while tail:
            cnt += 1
            if cnt == pos:
                break
            tail = tail.next

        dummy = tail.next
        tail.next = new_node
        new_node.next = dummy


    def delete_at(self, pos: int) -> None:
        cnt = 0
        if cnt == pos:
            self.head = self.head.next
            return
        
        dummy = self.head
        while dummy:
            cnt += 1
            if pos == cnt:
                break
            dummy = dummy.next

        if cnt == len(self):
            dummy = None
            return
        elif cnt > len(self):
            return False

        dummy.next = dummy.next.next


    def delete_val(self, val: int) -> bool:
        if self.head.val == val:
            self.head = self.head.next
            return True
        
        curr = self.head
        flag = False
        while curr.next:
            if curr.next.val == val:
                flag = True
                break
            curr = curr.next

        if flag:
            curr.next = curr.next.next
            return True
        else:
            return False


    def delete_val2(self, val):
        #dummy = ListNode(val)
        if self.head.val == val:
            self.head = self.head.next
            return True

        curr = self.head
        while curr.next:
            if curr.next.val == val:
                curr.next = curr.next.next
                return True
            curr = curr.next

        return False

    def delete_at2(self, pos):
        if self.head is None:
            return False
        elif pos > len(self):
            return False
        elif pos == 0:
            self.head = self.head.next
            return True

        dummy = self.head
        for _ in range(pos-1):
            dummy = dummy.next

        dummy.next = dummy.next.next
        return True
    
    def insert_at2(self, pos: int, val: int) -> bool:
        new_node = ListNode(val)
        if self.head is None or pos == 0:
            new_node.next = self.head
            self.head = new_node
            return True

        
        tail = self.head
        for _ in range(pos-1):
            tail = tail.next

        temp = tail.next
        tail.next = new_node
        new_node.next = temp
        return True

    def delete_at2(self, pos: int) -> bool:
        if self.head is None or pos > len(self):
            return False

        if pos == 0:
            self.head = self.head.next
            return True

        tail = self.head
        for _ in range(pos-1):
            tail = tail.next
            
        tail.next = tail.next.next
        return True

    def search(self, val: int) -> bool:
        tail = self.head
        while tail:
            if tail.val == val:
                return True
            tail = tail.next

        return False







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


print(" ------------------>  ")

def display2(head: Optional[ListNode]) -> None:
    while head:
        print(head.val, end=" -> ")
        head = head.next
    print()


"""
kth_from_end, middle_node, reverse_ll
"""

def reverse_ll(head: Optional[ListNode]) -> Optional[ListNode]:
    if head is None:
        return None

    prev = None
    curr = head
    while curr:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt

    return prev

def middle_node(head: Optional[ListNode]) -> int:
    if head is None:
        return -1

    slow = head
    fast = head.next
    while fast:
        fast = fast.next.next
        slow = slow.next

    return slow.val

def kth_from_end(head: Optional[ListNode], k: int) -> int:
    if head is None:
        return -1

    fast = head
    for _ in range(k):
        if fast is None:
            return -1
        fast = fast.next

    slow = head
    while fast:
        fast = fast.next
        slow = slow.next

    return slow.val

def has_cycle2(head: Optional[ListNode]) -> bool:
    hm = {}
    curr = head
    while curr:
        if curr in hm:
            return True
        hm[head] = 1
        curr.next

    return False

def has_cycle(head: Optional[ListNode]) -> bool:
    if head is None:
        return False

    slow = head
    fast = head.next

    while fast:
        fast = fast.next.next
        slow = slow.next

        if fast == slow:
            return True

    return False

arr = [4, 5, 6, 7, 8]
node = build_list(arr)
curr = reverse_ll(node)
mid_val = middle_node(curr)
kth_node = kth_from_end(curr, 1)
t = curr
while t.next:
    t = t.next

t.next = curr
is_loop = has_cycle(curr)
is_loop2 = has_cycle2(curr)
print(is_loop2)
#display2(curr)
print(kth_node)


# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None
from collections import defaultdict
class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        curr = head
        seen = defaultdict()
        cnt = 0
        while curr:
            if curr in seen:
                return curr
            seen[curr] = 1
            cnt += 1
        
        return None
