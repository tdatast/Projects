
# value_1 = str(float(input("Welcome in our CoffeeShop. \ntype price"))) # перенесення \n на новий рядок
# value_2 = str(float(input("type amount")))
# print("Hello", end=" ") # and дає пробіл, а не з нового рядка
# print("World")

#Book_part_2

#Chapter 2
#list, tuple
# list_a = [1,2,3, "4", [34,  43, 55]] # Важливо! Список це змінний тип даний
# print(list_a[4][2])
#
# list_a_1 = list((3,4,5)) # створення списків
# print(type(list_a_1))
#
# tuple_a = ("a", "b", "c") # Важливо! Кортеж це НЕ змінний тип даних
# print(type(tuple_a))
# print(tuple_a)

#set and dict

# set_a = {3, 4, 5, 6}  # новий тип даних для мене, записати в Obsidian
# print(set_a, type(set_a))
# set_b = set([2, 4, 55, 89]) # перетворення списку в set,
# print(set_b, type(set_b))

# dict_a = {'fb': 3232,
#           432: 2323,
#           (43, 23, 11): [90, 11, 3]
#           }
# print(dict_a.get('fb')) # ключем не може бути змінний тип даних, лише незмінний, краще виводь через get()

# boll True, False

# a = True
# b = False
# print(a, b)
# p = bool('oskar')
# print(p, type(p))

# a = ''
# b = 0
# c = 0.0
# d = {}
# e = None
# f = []
# # це все коли буде False
# print(bool(a))
# print(bool(b))
# print(bool(c))
# print(bool(d))
# print(bool(e))
# print(bool(f))
#
# a_1 = ' '
# b_1 = -1
# f_1 = [[]]
# # це вже буде True
#
# print(bool(a_1))
# print(bool(b_1))
# print(bool(f_1))

# CHAPTER 3
# if, else, elif

# a = -11
# if a > 1:
#     print("4 is greater than 3")
#     print(33)
# else:
#     if a > -10:
#         print("a > 10")
#     else:
#         print("else")

# number = 298584
#
# if number > 1000000:
#     print('greater than 1000000')
# else:
#     if number > 100000:
#         print('between 100 000 and 1 000 000')
#     else:
#         if number > 10000:
#             print('between 10 000 and 100 000')
#         else:
#             if number > 100:
#                 print('between 100 and 10 000')
#             else:
#                 if number > 10:
#                     print('between 10 and 100')
#                 else:
#                     if number > 0:
#                         print('between 0 and 10')

# ось варіант з elif (коротший код і без відступів else)

# number = 298584
#
# if number > 1000000:
#     print('greater than 1000000')
# elif number > 100000:
#     print('between 100 000 and 1 000 000')
# elif number > 10000:
#     print('between 10 000 and 100 000')
# elif number > 100:
#     print('between 100 and 10 000')
# elif number > 10:
#     print('between 10 and 100')
# elif number > 0:
#     print('between 0 and 10')

# number = 100
#
# if number > 10: # головне, щоб пробіли спів падали, використовуй клавішу Tab для них або 4 пробіли
#     print('greater than 1000000')
# else:
#     print('less than 1000000')

# оператори порівняння: >, <, ==, !=, >=, <=, in, is
# print(2+3 == 5) # == - однакове
# print(2+3 != 65) # != - НЕоднакове
# a = 'Привіт, мене звати Богдан'
# print('Привіт' in a) # in - чи є входження
# print('т' not in a)
# b = 100
# print(a is b) # is - перевіряє id

# цикли for, while

# while (він потрібен аби дотримуватись певної умови)

# a = 10
# import time
#
# while a <= 20:
#     time.sleep(5) # через кожні 5 секунд буде давати "a", вданому випадку, щоб не було без кінечного циклу, є обмеження time
#     print(a)

# for (він потрібен, щоб пройтись по якійсь послідовності)

# list_a = [3, 5, 7]
#
# for i in range(5):
#     print(i)

# a = list(range(10, 100, 3))
# print(a, type(a))

# marks = [10, 12, 11, 8, 10] # цикл оцінок та їх індексів
# for index in range(len(marks)):
#     print(index, end=' mark->')
#     print(marks[index])

# marks = [10, 12, 11, 8, 10] # вданому випадку через функцію enumerate
# for index, value in enumerate(marks):
#     print(index, end=' mark->')
#     print(value)

# marks = [10, 12, 11, 8, 10] # вданому випадку через функцію enumerate
# students = ['Мельник', 'Шевченко', 'Коваленко', 'Бондаренко', 'Бойко']
# for index, value in enumerate(marks):
#     print(students[index], end=' mark->')
#     print(value)

# (Бібліотека) random
import random

# dict_answers = {0: 'Так',
#                 1: 'Ні',
#                 2: 'Нічого'
#                 }
#
# print(dict_answers.get(random.randint(0,2)))

# a = 7
# b = 2
# print(a//b) # ділення націло (дізнаємось скільки разів ділимо число a на число b)

# a = 13
# b = 5
# print(a % b) # залишок від ділення (тобто остача)