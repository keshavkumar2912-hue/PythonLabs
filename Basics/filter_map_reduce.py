
from functools import reduce


from functools import reduce


nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# evens = []
# for i in nums:
#     if i % 2 == 0:
#         evens.append(i)

is_even = lambda x: x % 2 == 0;
evens = list(filter(is_even, nums))
doubles = list(map(lambda x: x * 2, evens))
sum = reduce(lambda x, y: x + y, doubles)
print(evens)
print(doubles)
print(sum)