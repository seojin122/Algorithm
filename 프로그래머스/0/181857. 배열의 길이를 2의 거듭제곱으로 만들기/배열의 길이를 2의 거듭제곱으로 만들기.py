import math

def solution(arr):
    while(True):
        if math.log2(len(arr)).is_integer():
            return arr
        else:
            arr.append(0)