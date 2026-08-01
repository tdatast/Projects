# lesson_11

# print("Hi")
# name = input("what is your name?")
# print(name, "Nice to meet you")
#
# print("Hi")
# name = input("what is your name?")
# print(name, "Nice to meet you")
#
# print("Hi")
# name = input("what is your name?")
# print(name, "Nice to meet you")

# def foo():
#     print("Hello")
#     name = input("what is your name?")
#     print(name, "Nice to meet you")
#
# foo()
# foo()
# foo()

#task_1

# def foo():
#     print("Від всього колекутиву вітаємо з днем народження!")

# foo()
# foo()
# foo()

# task_2


# def foo():
#      numbers_1 = int(input("Введіть перше число: "))
#      numbers_2 = int(input("Введіть друге число: "))
#      sum_num = numbers_1 + numbers_2
#      print(sum_num)
#
# foo()
# foo()
# foo()


# task_3

# def foo():
#     list_1 = [2, 3, 4, 5]
#     sum_all = sum(list_1)
#     var_1 = sum_all / len(list_1)
#     print(var_1)
#
# foo()

# lesson_12

# def add(number_one, number_two):
#     result = number_one + number_two
#     print(result)
#
# add(3, 5)

# def add(number_one, number_two):
#     result = number_one + number_two
#     print(result)
#
# our_result = add(3, 5)
# print(our_result) # повертає None

# def add(number_one, number_two):
#     result = number_one + number_two
#     return (result) # повертає функція
#
#
# def exp(number):
#     return number ** 2
#
# our_result = exp(add(3, 5))
# print(our_result)

#task_1
# def add(num1, num2):
#     result = num1 / num2
#     return (result)
#
# var_1 = add(18, 2)
# print(var_1)

# task_2
# def check_even_odd(number):
#     # Перевіряємо, чи ділиться число на 2 без остачі
#     if number % 2 == 0:
#         return "Even"
#     else:
#         return "Odd"

#  Перевірка роботи функції
# result1 = check_even_odd(3)
# print(result1)

#task_3

# def find_max(num1, num2, num3):
#     if num1 > num2 and num1 > num3:
#         return num1
#     elif num2 > num1 and num2 > num3:
#         return num2
#     elif num3 > num1 and num3 > num2:
#         return num3
# print(find_max(4, 5, 2))

# lesson_13
def add(number_one, number_two):
    result = number_one + number_two
    return (result)

def exp (number):
    return number ** 2

our_result = exp(add(3, 5))
print(our_result)