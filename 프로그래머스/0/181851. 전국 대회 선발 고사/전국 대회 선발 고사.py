def solution(rank, attendance):
    students={rank[i]: i for i in range(len(rank)) if attendance[i]}
    top3 = [students[r] for r in sorted(students)[:3]]
    return 10000 * top3[0] + 100 * top3[1] + top3[2]