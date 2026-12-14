def solution(strArr):
    count={}
    for ch in strArr:
        count[len(ch)] = count.get(len(ch),0) + 1
    return max(count.values())