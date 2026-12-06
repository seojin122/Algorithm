def solution(arr, flag):
    answer = []
    for i, num in enumerate(arr):
        if flag[i]:
            for _ in range(num * 2):
                answer.append(num)
        else:
            for _ in range(num):
                answer.pop(-1)
    return answer