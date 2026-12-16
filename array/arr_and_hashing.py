from collections import Counter, defaultdict
def first_uni(s: str):
    freq = Counter(s)
    res = ""
    for key, val in freq.items():
        if val == 1:
            return key

    return ""


print(first_uni("oommkaar"))
#----


def maj_ele(nums):
    res = nums[0]
    cnt = 0

    for i in range(1, len(nums)):
        if nums[i] == res:
            cnt += 1

        elif cnt == 0:
            res = nums[i]
        else:
            cnt -= 1

    return res


# -----

def missing_num(nums): #mathematics
    n = len(nums)
    return n * (n+1)//2 - sum(nums)

print(missing_num([0, 1, 2, 3, 5]), "yoo")

def missing_num(nums):
    seen = set(nums)
    for i in range(len(nums)+1):
        if i not in seen:
            return i

    return -1

def xor_missing_num(nums):
    res = 0
    for i in range(len(nums)+1):
        res ^= i

    for n in nums:
        res ^= n

    return res
print(xor_missing_num([0, 1, 2, 4]), "hey xor")

def miss_num(nums):
    return abs(sum(nums) - sum(range(len(nums)+1)))

print(miss_num([0, 1, 2, 4, 5]), "lets go")



# -------------------------


def single_num(nums):
    # return the singel distinct number.
    ...


def inter_arr(nums1, nums2):
    freq = defaultdict(int)
    res = []

    for n in nums1:
        freq[n] = freq.get(n, 0)+1

    for n in nums2:
        if n in freq and freq[n] > 0:
            res.append(n)
            freq[n] -= 1

    return res

# if both n1 and n2 is sorted then we can use the two pointes.
# for tow pointer the arrys must be sorted.
def tp_inter_arr(nums1, nums2):
    res = []
    n = len(nums1)
    m = len(nums2)
    i = 0
    j = 0
    while i < n and j < m:
        if nums1[i] == nums2[j]:
            res.append(nums1)
            i += 1
            j += 1
        elif nums1[i] > nums2[j]:
            j += 1
        else:
            i += 1

    return res



# ---------------------------
"""
i dont' understand how to solve this solution wiht hair and tortoise technique and 
what is n==1 return value - how could it determine the true or false bsis on n==1?
"""

def happy_number(n):
    #this required one more helpe rfunction to device the integer.
    seen = set()
    while n != 1:
        if n in seen:
            return False
        
        seen.add(n)

        total = 0
        while n:
            """
            alternate to divmod is 
            d = x%10 #whic return the last digit
            x //= 10 #which returns the remaining digits except last one.
            """
            x, d = divmod(x, 10)
            total += d * d

        n = total

    return False


# -------------------------------------------

def lng_cns_seq(nums):
    res = 0
    seen = set(nums)
    for n in seen:
        if n-1 not in seen:
            crr = 1
            while n+crr in seen:
                crr += 1

            res = max(res, crr)

    return res

# -----------------------------------------------

def top_k_frq_ele(nums, k):
    bkts = [[] for _ in range(len(nums)+1)]
    freq = Counter(nums)
    for key, val in freq.items():
        bkts[val].append(key)

    res = []
    for i in range(len(bkts)-1, 0, -1):
        for n in bkts[i]:
            res.append(n)
            if len(res)==k:
                return res

    return res


"""
heap approach: using the hashmap.
"""
def top_k_freq_heap(nums, k):
    heap = []
    freq = Counter(nums)

    for key, val in freq.items():
        heapq.heappush(heap, (-val, key))

    res = []
    while heap and k > 0:
        ans = heapq.heappop(heap)[1]
        res.append(ans)
        k -= 1

    return res


# ------------------------------


def lng_sub_w_rep(s):
    seen = set()

    res = 0
    left = 0
    for right in range(len(s)):
        while s[right] in seen:
            seen.remove(s[left])
            left += 1

        seen.add(s[right])
        res = max(res, right-left+1)

    return res


# --------------------------------

def findMaxAve(nums, k):
    win = sum(nums[:k])
    crr = win

    for right in range(k, len(nums)):
        crr += nums[right]
        crr -= nums[right-k]

        win = max(win, crr)

    return win/k

# -----------------------------------


def maxVol(s, k):
    v = set("aeiou")
    res = 0

    for c in s[:k]:
        if c in v: res += 1

    crr = res

    for right in range(k, len(s)):
        if s[right] in v:
            crr += 1

        if s[right-k] in v:
            crr -= 1

        res = max(res, crr)


    return res

# --------------------------------------------

def maxSumSub(target, nums):
    res = float("inf")

    left = 0
    crr = 0
    for right in range(len(nums)):
        crr += nums[right]
        while crr >= target:
            res = min(res, right-left+1)
            crr -= nums[left]
            left += 1

    return res if res != float("inf") else 0



# ----------------------------------------------


def longestOnes(nums, k):
    res = 0
    zero = 0
    l = 0

    for r in range(len(nums)):
        if nums[r] == 0:
            zero += 1

        while zero > k:
            if nums[l] == 0:
                zero -= 1
            left += 1

        res = max(res, r-l+1)
    
    return res


# ----------------------------------------------------


