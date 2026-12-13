# def add(num1, *num2):
#     print("First number:", num1)
#     print("Additional numbers:", num2)
#     print("First number:", type(num1))
#     print("Additional numbers:", type(num2))
#     sum = num1
#     for number in num2:
#         sum += number
#     print("Sum of all numbers:", sum)
#     return sum

# result = add(5, 3, 7, 9)
# print(result)

def person(name, **lkwlarge):
    print("Name:", name)
    print("Additional keyword arguments:", lkwlarge)
    print("Name type:", type(name))
    print("Additional keyword arguments type:", type(lkwlarge))

person("Alice", age=30, loc ='pune', country='India')