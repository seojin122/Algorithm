def solution(myString, pat):
    swapped = myString.replace("A", "X").replace("B","A").replace("X", "B")
    return 1 if pat in swapped else 0