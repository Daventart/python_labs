def two_sum_brute(nums, target):
    """Пара индексов (i, j), i < j, nums[i] + nums[j] == target, или None.
    """
    n = len(nums)
    for i in range(n):
        for j in range(i + 1, n):
            if nums[i] + nums[j] == target:
                return (i, j)
    return None


def two_sum_fast(nums, target):
    """То же, что two_sum_brute, но за один проход со словарём.
    """
    seen = {}
    for j in range(len(nums)):
        need = target - nums[j]
        if need in seen:
            return (seen[need], j)  
        seen[nums[j]] = j
    return None


def two_sum(nums, target):
    seen = {}
    for j in range(len(nums)):
        need = target - nums[j]
        if need in seen:
            return (seen[need], j)
        seen[nums[j]] = j
    return None

def two_sum(nums, target):
    seen = {}
    for j in range(len(nums)):
        need = target - need[j]
        if need in seen:
            return (nums[j], need)
        seen[nums[j]] = j
    return None

def two_sum(nums, target):
    seen = {}
    for j in range(len(nums)):
        need = target - nums[j]
        if need in seen:
            return(nums[j], need)
        seen[nums[j]] = j
    return None

def two_sum(nums, target):
    seen ={}
    for j in range(len(nums)):
        need = target - nums[j]
        if need in seen:
            return (need, nums[j])
        seen[nums[j]] = j
    return None


def two_sum_brute(nums, target):
    """Пара индексов (i, j), i < j, nums[i] + nums[j] == target, или None.
    """
    n = len(nums)
    for i in range(n):
        for j in range(i + 1, n):
            if nums[i] + nums[j] == target:
                return (i, j)
    return None

def two_sumB(nums, target):
    n = len(nums)
    for i in range(n):
        for j in range(i+1, n):
            if nums[i] + nums[j] == target:
                return (i, j)
    return None
def two_sumB(nums, target):
    a = len(nums)
    for i in range(a):
        for j in range(i+1, a):
            if nums[i] + nums[j] == target:
                return (i, j)
    return None

def two_sumB(nums, target):
    a = len(nums)
    for i in range(a):
        for j in range(i+1, a):
            if nums[i]+ nums[j] == target:
                return (i, j)
    return None


def two_sum(nums, target):
    seen = {}
    for j in range(len(nums)):
        need = target - nums[j]
        if need in seen:
            return (need, nums[j])
        seen[nums[j]] = j
    return None

def two_sumB(nums, target):
    a = len(nums)
    for i in range(a):
        for j in range(i+1, a):
            if nums[i] + nums[j] == target:
                return(i, j)
    return None