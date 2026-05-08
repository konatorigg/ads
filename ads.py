#1
# x = int(input())
# def bigSorting(arr):
#     if len(arr) == 1:
#         return arr
#     mid = len(arr) // 2
#     left_r = bigSorting(arr[:mid])
#     right_r = bigSorting(arr[mid:])
#     res = []
#     i = 0
#     j = 0
#     while i < len(left_r) and j < len(right_r):
#         if int(left_r[i]) < int(right_r[j]):
#             res.append(left_r[i])
#             i += 1
#         else:
#             res.append(right_r[j])
#             j += 1
#     res += left_r[i:]
#     res += right_r[j:]
#     return res
# def inserting_arr(x):
#     mas = []
#     for i in range(x):
#         mas.append(input())
#     return mas
# array = inserting_arr(x)
# print()
# for i in bigSorting(array):
#     print(i)

#2
# x = int(input())
# def insertionSort1(n, arr):
#     key = arr[-1]
#     i = n - 2
#     while i >= 0 and arr[i] > key:
#         arr[i + 1] = arr[i]
#         print(*arr)
#         i -= 1
#     arr[i + 1] = key
#     print(*arr)
#
# def inserting_arr(x):
#     mas = list(map(int, input().split()))
#     if len(mas) != x:
#         print("Ooops len of massive does not match with x")
#     return mas
# array = inserting_arr(x)
# insertionSort1(x, array)

#3
# s = int(input())
# def inserting_arr(x):
#     mas = list(map(int, input().split()))
#     if len(mas) != x:
#         print("Ooops len of massive does not match with x")
#     return mas
# array = inserting_arr(s)
# for i in range(1, s):
#     key = array[i]
#     j = i - 1
#
#     while j >= 0 and array[j] > key:
#         array[j + 1] = array[j]
#         j -= 1
#     array[j + 1] = key
#     print(*array)
#
# #4
# s = int(input())
# def quickSort(arr, p):
#     left = []
#     equal = []
#     right = []
#     for i in arr:
#         if i < p:
#             left.append(i)
#         elif i == p:
#             equal.append(i)
#         else:
#             right.append(i)
#
#     res = left + equal + right
#     return res
# def inserting_arr(x):
#     mas = list(map(int, input().split()))
#     if len(mas) != x:
#         print("Ooops len of massive does not match with x")
#     return mas
# array = inserting_arr(s)
# pivot = array[0]
# print("{" + "".join(map(str, quickSort(array, pivot))) + "}")

#5
# s = int(input())
# def mergeSort(arr):
#     if len(arr) == 1:
#         return arr
#     mid = len(arr) // 2
#     left_r = mergeSort(arr[:mid])
#     right_r = mergeSort(arr[mid:])
#     result = []
#     i = 0
#     j = 0
#     while i < len(left_r) and j < len(right_r):
#         if left_r[i] < right_r[j]:
#             result.append(left_r[i])
#             i += 1
#         else:
#             result.append(right_r[j])
#             j += 1
#     result += left_r[i:]
#     result += right_r[j:]
#     return result
# def findMedian(massive):
#     res = 0
#     res += massive[len(massive) // 2]
#     return res
# def inserting_arr(x):
#     mas = list(map(int, input().split()))
#     if len(mas) != x:
#         print("Ooops len of massive does not match with x")
#     return mas
# array = inserting_arr(s)
# sorted_arr = mergeSort(array)
# print(findMedian(sorted_arr))

#6
# s = int(input())
# def mergeSort(arr):
#     if len(arr) <= 1:
#         return arr
#     mid = len(arr) // 2
#     left_r = mergeSort(arr[:mid])
#     right_r = mergeSort(arr[mid:])
#     result = []
#     i = 0
#     j = 0
#     while i < len(left_r) and j < len(right_r):
#         if left_r[i] < right_r[j]:
#             result.append(left_r[i])
#             i += 1
#         else:
#             result.append(right_r[j])
#             j += 1
#     result += left_r[i:]
#     result += right_r[j:]
#     return result
# def closestNumbers(massive):
#     minimum_dif = float('inf')
#     pairs = []
#     for i in range(len(massive) - 1):
#         diff = massive[i + 1] - massive[i]
#         if diff < minimum_dif:
#             minimum_dif = diff
#             pairs = [(massive[i], massive[i + 1])]
#         elif diff == minimum_dif:
#             pairs.append((massive[i], massive[i + 1]))
#     return pairs
# def inserting_arr(x):
#     mas = list(map(int, input().split()))
#     if len(mas) != x:
#         print("Ooops len of massive does not match with x")
#     return mas
# array = inserting_arr(s)
# sorted_arr = mergeSort(array)
# for a, b in closestNumbers(sorted_arr):
#     print(a, b, end=" ")

#7
# import sys
# def solve():
#     input_data = sys.stdin.read().split()
#     if not input_data:
#         return
#     n = int(input_data[0])
#     buckets = [[] for _ in range(100)]
#     idx = 1
#     for i in range(n):
#         x = int(input_data[idx])
#         s = input_data[idx + 1]
#         if i < n // 2:
#             buckets[x].append("-")
#         else:
#             buckets[x].append(s)
#         idx += 2
#     result = []
#     for b in buckets:
#         result.extend(b)
#     print(*result)
# if __name__ == "__main__":
#     solve()

#8
# s = int(input())
# def mergeSort(arr):
#     if len(arr) <= 1:
#         return arr
#     mid = len(arr) // 2
#     left_r = mergeSort(arr[:mid])
#     right_r = mergeSort(arr[mid:])
#     result = []
#     i = 0
#     j = 0
#     while i < len(left_r) and j < len(right_r):
#         if left_r[i] < right_r[j]:
#             result.append(left_r[i])
#             i += 1
#         else:
#             result.append(right_r[j])
#             j += 1
#     result += left_r[i:]
#     result += right_r[j:]
#     return result
# def inserting_arr(x):
#     mas = list(map(int, input().split()))
#     if len(mas) != x:
#         print("Ooops len of massive does not match with x")
#     return mas
# def solve(mas):
#     if not mas:
#         return
#     max_l = 0
#     left = 0
#     for right in range(len(mas)):
#         while mas[right] - mas[left] > 10:
#             left += 1
#         cur_l = right - left + 1
#         if cur_l > max_l:
#             max_l = cur_l
#     print(max_l)
# array = inserting_arr(s)
# sorted_arr = mergeSort(array)
# solve(sorted_arr)

#9
# import bisect
# def solve9(a, x):
#     a = sorted(list(set(a)))
#     z = x + 1
#     i = bisect.bisect_left(a, z)
#     while i < len(a) and a[i] == z:
#         z += 1
#         i += 1
#     return z
# n, q = map(int, input().split())
# a = list(map(int, input().split()))
# for _ in range(q):
#     x = int(input())
#     print(solve9(a, x))

#10
# def hackerlandRadioTransmitters():
#     try:
#         s = input().split()
#         if not s:
#             return
#         n, k = int(s[0]), int(s[1])
#         x = input().split()
#         while len(x) < n:
#             x += input().split()
#         x = sorted(list(set(map(int, x))))
#         n = len(x)
#         i = 0
#         ans = 0
#         while i < n:
#             ans += 1
#             loc = x[i] + k
#             while i < n and x[i] <= loc:
#                 i += 1
#             p = x[i - 1]
#             loc = p + k
#             while i < n and x[i] <= loc:
#                 i += 1
#         print(ans)
#     except:
#         pass
# hackerlandRadioTransmitters()

#11
# def missingNumbers():
#     try:
#         n = int(input())
#         a = list(map(int, input().split()))
#         m = int(input())
#         b = list(map(int, input().split()))
#         d = {}
#         for x in b:
#             d[x] = d.get(x, 0) + 1
#         for x in a:
#             d[x] = d.get(x, 0) - 1
#         r = sorted([k for k, v in d.items() if v > 0])
#         print(*r)
#     except:
#         pass
# missingNumbers()

#12
# n = int(input())
# p = list(map(int, input().split()))
# v = sorted([(p[i], i) for i in range(n)], reverse=True)
# m = 10**18
# for i in range(n - 1):
#     if v[i][1] < v[i + 1][1]:
#         d = v[i][0] - v[i + 1][0]
#         if d < m:
#             m = d
# print(m)

#13
# def gridlandMetro():
#     try:
#         line = input().split()
#         if not line:
#             return
#         n, m, k = map(int, line)
#         d = {}
#         for _ in range(k):
#             r, c1, c2 = map(int, input().split())
#             if r not in d:
#                 d[r] = []
#             d[r].append([c1, c2])
#         occ = 0
#         for r in d:
#             t = sorted(d[r])
#             s, e = t[0]
#             for i in range(1, len(t)):
#                 ns, ne = t[i]
#
#                 if ns <= e:
#                     e = max(e, ne)
#                 else:
#                     occ += (e - s + 1)
#                     s, e = ns, ne
#             occ += (e - s + 1)
#         print(n * m - occ)
#     except:
#         pass
# gridlandMetro()