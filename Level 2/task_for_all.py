# lesson_8 / task_1

# # 1. Приймаємо рядок від користувача
# user_string = input("Введіть рядок: ")

# # 2. Перевіряємо, чи складається він лише з літер
# if user_string.isalpha():
#     # Якщо так — переводимо у верхній регістр за допомогою upper()
#     result = user_string.upper()
#     print("Рядок складається лише з літер. Результат:", result)
# else:
#     # Якщо ні — видаляємо всі пробіли, замінюючи їх на порожній рядок ""
#     result = user_string.replace(" ", "")
#     print("Рядок містить інші символи. Результат без пробілів:", result)

# task_2
# str_1 = "The best programming language is Python"
# count_1 = str_1.count("Python")
# find_1 = str_1.find("Python")

# print(count_1, find_1)

# task_3
# # 1. Запитуємо номер телефону
# raw_number = input("Введіть ваш номер телефону: ")
#
# # 2. ОДРАЗУ очищаємо його від пробілів по боках
# cleaned_number = raw_number.strip()
#
# # 3. Перевіряємо очищений номер: чи складається він ТЕПЕР лише з цифр
# if cleaned_number.isdigit():
#     print(f"Дякуємо! Номер коректний: {cleaned_number}")
# else:
#     print("Помилка: Номер повинен містити лише цифри (без знаків '+', '-' чи пробілів усередині).")

# lesson_9 / task_1
# name = "Max"
# age = 20
#
# f_str = f"Мене звати {name}, через 5 років мені буде {age + 5}"
# print(f_str)

#task_2
# product = "apple"
# price = float(4.99)
# number = 10
#
# srt_format = "Ви придбали: {}, за ціною: {}, в кількості: {}".format(product, price, number)
# print(srt_format)

#task_3
# name_city = "Oslo"
# postcode = 8237
#
# conc_str = "Назва міста:" + name_city + ". Поштовий індекс:" + str(postcode) + " міста"
# print(conc_str)

# lesson_10 / task_1

# my_tuple = (1, 2, 3, 4, 5)
# print(my_tuple[0])
# print(my_tuple[4])

#task_2
# my_tuple = 11, 23, 10, 123, 95, 10, 29, 10
# print(10 in my_tuple)
# print(my_tuple.count(10))

#task_3
# list_items = ["apple", "banana", "cherry"]
# my_tuple = tuple(["apple", "banana", "cherry"])
#
# my_tuple[0] = "mango"
# print(my_tuple)

# lesson_11 / task_1

# list_1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# print(list_1[2::4])

# task_2
# str_1 = input("Введіть рядок: ")
# print(str_1[::-1])

#task_3

# list_1 = [1, 2, 43, 4, 6, 7, 8, 44, 212, 111]
# print(list_1[::2])

# lesson_12 / task_1

# list_items = ["apple", "banana", "orange"]
# list_items.append("mango")
# # print(list_items)
# new_list_items = ["sugar", "tea", "milk"]
# list_items.extend(new_list_items)
# print(list_items)

# task_2
# l_1 = [1, 2, 3, 4, 5]
# del_number = l_1.pop(3)
# print(l_1)

#task_3
# list_names = ["Karl", "Max", "Alex", "Mike"]
# list_names.sort()
#
# list_names.reverse()
# print(list_names)

# lesson_13 / task_1

# total_min = int(input("Введіть кількість хвилин: "))
# one_hour = 60
# total_hours = total_min // one_hour
# print(total_hours)
# last_hour = total_min % one_hour
# print(last_hour)

#task_2
# sweets = 25
# children = 7
# sweet_for_person = sweets // children
# print(sweet_for_person)
# last_sweets = sweets % children
# print(last_sweets)

# task_3
# number = int(input("Enter a number: "))
# var_1 = number % 2
# print(f"Вітаю, число парне!", var_1)

#lesson_14 / task_1

# for i in range(1,21,2):
#     print(i)

# for number in range(1, 21):
#      # Якщо остача від ділення на 2 НЕ дорівнює 0 (або дорівнює 1)
#     if number % 2 != 0:
#         print(number)

# task_2

# for i in range(5):
#     for j in range(5):
#         print("*", end=" ")

#     print()

# task_3
# # Фіксоване число, для якого будуємо таблицю
# number = 5

# # Перебираємо числа від 1 до 10 (11 не включається)
# for i in range(1, 11):
#     result = number * i
#     # Використовуємо f-рядок для красивого виводу
#     print(f"{number} x {i} = {result}")

# lesson_15 / task_1

# dict_1 = {"Alex": 5564,
#           "Bohdan": 2278,
#           "Olga": 1106
#           }
# print(dict_1)

#task_2

# new_var = dict([["first_key", "first_value"], ["second_key", "second_value"]])
# print(new_var)

#task_3

# dict_5 = dict.fromkeys(["apple", "banana", "cherry"], 14)
# print(dict_5)

# lesson_16 / task_1

# dict_1 = {"key_1": "value_1", "key_2": "value_2"}
# print(dict_1.get("key_3", "Дані відсутні"))

# task_2

# dict_2 = {"key_1": "value_1", "key_2": "value_2", "key_3": "value_3"}
#
# for key, value in dict_2.items():
#     print(key, value)

#task_3






# dict_3 = {"key_1": "value_1", "key_2": "value_2", "key_3": "value_3", "key_4": [1, 2 ,34]}
# another_dict_3 = deepcopy(dict_3)
# another_dict_3.update({"add": "value_3"})
# another_dict_3["key_4"].append("value_22")
# print(dict_3)
# print(another_dict_3)

# lesson_17 / task_1

# air_temperature = int(input("Введіть температуру повітря: "))

# if air_temperature > 25:
#     print("Спекотно")
# elif 15 < air_temperature <= 25:
#     print("Тепло")
# else:
#     print("Холодно")

#task_2

# # 1. Отримуємо кількість балів від користувача (можуть бути дробові)
# score = float(input("Введіть кількість балів студента (0-100): "))
#
# # 2. Перевіряємо відповідність балів до оцінок
# if 90 <= score <= 100:
#     grade = "A"
# elif 80 <= score < 90:
#     grade = "B"
# elif 70 <= score < 80:
#     grade = "C"
# elif 60 <= score < 70:
#     grade = "D"
# elif 0 <= score < 60:
#     grade = "F"
# else:
#     grade = None
#
# print(grade)

# task_3
# # 1. Запитуємо два числа у користувача
# num1 = float(input("Введіть перше число: "))
# num2 = float(input("Введіть друге число: "))
#
# # 2. Запитуємо бажану операцію
# operation = input("Оберіть операцію (+, -, *, /): ").strip()
#
# # 3. Вибір операції та обчислення через elif
# if operation == "+":
#     result = num1 + num2
#     print(f"Результат: {num1} + {num2} = {result}")
#
# elif operation == "-":
#     result = num1 - num2
#     print(f"Результат: {num1} - {num2} = {result}")
#
# elif operation == "*":
#     result = num1 * num2
#     print(f"Результат: {num1} * {num2} = {result}")
#
# elif operation == "/":
#     # Перевірка ділення на нуль
#     if num2 != 0:
#         result = num1 / num2
#         print(f"Результат: {num1} / {num2} = {result}")
#     else:
#         print("Помилка: На нуль ділити не можна!")
#
# else:
#     print("Помилка: Невідома операція! Будь ласка, оберіть +, -, * або /.")

# lesson_18 / task_1

# def sey_hello():
#     print("Від всього колективу вітаємо з днем народження!")
#
# sey_hello()
# sey_hello()
# sey_hello()

#task_2

# def foo():
#     print("-" * 20)
# foo()

#task_3
# def print_my_info():
#      print("Олександр, розробник")
#  for i in range(3):
#      print_my_info()

#lesson_19 / task_1


# def foo(number_one, number_two):
#     result = number_one + number_two
#     return (result)
#
# var_1 = foo(2,3)
# print(var_1)

#task_2
# str_1 = input("Введіть будь ласка рядок: ")
#
# def foo():
#     result = len(str_1)
#     return (result)
#
# str_full = foo()
# print(str_full)

#task_3



# def nums(num_1):
#     result = num_1 + 10
#     return (result)
#
# def multiply(num_2):
#     result = num_2 * 2
#     return (result)
#
# var_1 = multiply(nums(5))
# print(var_1)

# lesson_20 / task_1



