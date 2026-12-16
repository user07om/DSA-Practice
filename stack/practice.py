#implement the stacks:
class Stacks:
    def __init__(self):
        self.nums = []

    def is_empty(self) -> bool:
        if len(self.nums) == 0:
            return True
        return False
    
    def peak(self) -> int:
        if not self.is_empty():
            return self.nums[-1]
        return -1

    def push(self, val) -> None:
        self.nums.append(val)

    def pop(self) -> int:
        try:
            ele = self.nums.pop()
            return ele
        except IndexError:
            return -1


stk = Stacks()

stk.push(1)
stk.push(2)
stk.push(3)
print(stk.peak())
print(stk.is_empty())
stk.pop()
print(stk.is_empty())
print(stk.peak())

print(stk.nums)



# linked list version of stack.

class LinkList:
    def __init__(self, val = -1, next = None):
        self.val = val
        self.next = None

class LLStack:
    def __init__(self):
        self.list = None
        self.peak = self.list
        self.secpeak = self.peak

    def push(self, val):
        new_node = LinkList(val)
        if self.is_empty():
            self.list = new_node
            self.peak = self.list
            self.secpeak = self.list
            return

        self.secpeak = self.peak
        self.peak.next = new_node
        self.peak = new_node


    def pop(self):
        if self.is_empty():
            return None

        self.secpeak.next = None
        self.peak = self.secpeak
        
        #udpate the seclast node.
        if self.list == self.peak:
            self.secpeak = self.list
        else:
            curr = self.list
            sec = None
            while curr.next:
                sec = curr
                curr = curr.next

            self.secpeak = sec


    def is_empty(self):
        if self.list is None:
            return True
        return False



def display(head):
    if head is None:
        return None

    curr = head
    while curr:
        print(curr.val, end=" -> ")
        curr = curr.next

    print()

print("Yooooo --- Linked list based stack operations!")

llstr = LLStack()

print(llstr.is_empty())
llstr.push(1)
llstr.push(2)
llstr.push(3)

llstr.pop()
llstr.pop()

display(llstr.list)

print(llstr.secpeak.val)


import threading


class ThreadStack(Stacks):
    def __init__(self):
        super().__init__()
        self.lock = threading.Lock()

    def push(self, val):
        with self.lock:
            super().push(val)

    def pop(self):
        with self.lock:
            super().pop()



# ---------------------------
# min and max stack...
# TRACK THE MIN ELEMENT THROUGHOUT THE ARRAY OPERATIONS. -- ONLY SINGLE ELEMENT.
# - when the pushing or popping we compare that with the the min/max variable and modify it's according to it.

# we use the diff track... while pushing and popping.
"""
here is the edge case, if pop use the multiple times then i cannot maintan the self.mn_ele variable
even i use the self.prev for handling the one pop, but for n number or pop's i need n number of 
variable to replace first position to second one. and thants not possible, 
so instead of just keeping the second variable as prev or n number of variable we initialize the 
temp array where we store the diff of current pushing element and current minimum element.
if the stack is empty we jsut store the 0 and first will be the minimum ofcourse.
"""      
class MinStack:
    def __init__(self):
        self.diff = []
        self.nums = []
        self.mval = float("inf")

    def is_empty(self) -> bool:
        return True if len(self.nums) == 0 else False

    def push(self, val) -> None:
        if self.is_empty():
            self.diff.append(0)
            self.nums.append(val)
            self.mval = val
            return 

        diffv = val - self.mval
        self.diff.append(diffv)
        self.nums.append(val)
        if val <= self.mval:
            self.mval = val


    def pop(self) -> int:
        if self.is_empty():
            return -1

        num = self.nums.pop()
        dnum = self.diff.pop()
        if num == self.mval:
            self.mval = self.mval - dnum

        return num

    def peak(self) -> int:
        if self.is_empty():
            return -1

        return self.nums[-1]



[5, 3, 7, 2]
mstk = MinStack()
mstk.push(5)
mstk.push(3)
mstk.push(7)
mstk.push(2)
mstk.pop()
mstk.pop()
mstk.pop()
#print(mstk.mval)


class MinStack(Stacks):
    def __init__(self):
        super().__init__()
        self.min_val = float("inf")

    def push(self, val) -> bool:
        if self.min_val >= val:
            self.min_val = val
        super().push((val, self.min_val))
        return True

    def pop(self) -> tuple:
        rem = super().pop()
        if not self.is_empty():
            self.min_val = self.nums[-1][1]
        return rem

    def is_empty(self):
        return super().is_empty()

mn_stk = MinStack()
mn_stk.push(2)
mn_stk.push(8)
rem1 = mn_stk.pop()
rem2 = mn_stk.pop()
#print(rem1, rem2, mn_stk.min_val)
#print(mn_stk.nums)


def next_smaller_element(nums1, nums2):
    hm = {}
    res = [-1 for _ in range(len(nums1))]

    stk = []
    for x in nums2:
        while stk and stk[-1] > x:
            prev = stk.pop()
            hm[x] = prev

        stk.append(x)


    return [hm.get(x, -1) for x in nums2]


print(next_smaller_element([], []))


# ----------------------------------------------------------------------
# youtube tuts coding....
# near largest element......................

#bruteforce appraoch.
def near_larget_ele(arr: list[int]) -> list[int]:
    res = [-1 for _ in range(len(arr))]
    
    i = 0
    while i < len(arr):
        flag = False
        j = i+1
        while j < len(arr):
            if arr[j] > arr[i]:
                res[i] = arr[j]
                break

            j += 1
        i += 1

    return res


arr = [1, 3, 2, 4]
#print(near_larget_ele(arr))

#Optimal approach:
def near_larg_ele(arr: list[int]) -> list[int]:
    n = len(arr)
    ans = [-1 for _ in range(n)]

    stk = []

    i = n-1
    while i >= 0 and i < n:
        print(i)
        #while stk:
        while stk:
            if stk[-1] > arr[i]:
                ans[i] = stk[-1]
                break
            #else:
            stk.pop()
        #else: stk.pop()

        stk.append(arr[i])
        i -= 1

    print(stk)
    return ans

#print(near_larg_ele([1, 3, 2, 4]))

#near gteater tto left.
def near_greate_left(arr: list[int]) -> list[int]:
    ans = [-1 for _ in range(len(arr))]

    stk = []
    for i in range(len(arr)):
        while stk:
            if stk[-1] > arr[i]:
                ans[i] = stk[-1]
                break

            stk.pop()
        stk.append(arr[i])

    return ans

#print(near_greate_left([1, 3, 2, 4]))


#near smallest to left
def smallest_to_left(arr: list[int]) -> list[int]:
    n = len(arr)
    ans = [-1 for _ in range(n)]

    stk = []
    for i in range(n):
        while stk:
            if arr[stk[-1]] < arr[i]:
                ans[i] = arr[stk[-1]]
                break
            else:
                stk.pop()
        stk.append(i)

    return ans 

print(smallest_to_left([4, 1, 2, 3]))


#nearest smaller to right:
def smaller_to_right(arr: list[int]) -> list[int]:
    n = len(arr)
    ans = [-1 for _ in range(n)]

    stk = []
    i = n-1
    while i >= 0 and i < n:
        while stk:
            if arr[stk[-1]] < arr[i]:
                ans[i] = arr[stk[-1]]
                break
            else:
                stk.pop()
        stk.append(i)
        i -= 1

    return ans

print(smaller_to_right([1, 0, 2, 1]))



#NGR, NGL, NSR, NSL
#NEAREST GREATEST TO THE RIGHT!
def NGR(arr: list[int]) -> list[int]:
    n = len(arr)
    res = [-1 for _ in range(n)]

    stk = []
    i = n-1
    while i >= 0 and i < n:
        while stk:
            if arr[stk[-1]] > arr[i]:
                res[i] = arr[stk[-1]]
                break
            else:
                stk.pop()

        stk.append(i)
        i -= 1

    return res

print(NGR([2, 3, 1, 4])) #-1, 4, 


def NSR(arr):
    n = len(arr)
    res = [-1 for _ in range(n)]

    stk = []
    for i in range(n-1, -1, -1):
        while stk:
            if arr[stk[-1]] < arr[i]:
                res[i] = arr[stk[-1]]
                break
            else:
                stk.pop()

        stk.append(i)

    return res

print(NSR([2, 3, 1, 4]))

