def solution(arr, n):
    if len(arr) % 2 ==0: #짝수
        for i in range(len(arr)):
            if i%2!=0:
                arr[i] +=n
    else: #홀수
        for i in range(len(arr)):
            if i%2==0:
                arr[i] +=n     
                
        
    return arr