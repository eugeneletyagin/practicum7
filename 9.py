N, K, R = map(int, input().split())
day = 1
l = N
while l < R:
    day += 1
    l = l * (1 + K / 100) # длина * коэф за день
print(day)
