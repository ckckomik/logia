from math import *

def czy(nums,q):
    for przedzial in q:
        for i in range(przedzial[0],przedzial[1]):
            nums[i]-=1
    for i in range(len(nums)):
        if nums[i]>0:
            return False
        return True

nums = eval(input())
q = eval(input())
print(czy(nums,q))
































