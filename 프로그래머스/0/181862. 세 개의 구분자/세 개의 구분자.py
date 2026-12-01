def solution(myStr):
    for ch in ['a', 'b', 'c']:
        myStr = myStr.replace(ch, ' ')
    answer = myStr.split()
    return answer if answer else["EMPTY"]