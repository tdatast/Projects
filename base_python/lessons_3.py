#
# var = 2
# new_var = bool(var)
# print(type(new_var), new_var)
# print()
#
# var_false = False
# var_true = True
# print(type(var_false), var_false)
# print(type(var_true), var_true)
# print()
#
# print(True and False) #False
# print(True and True)  #True

# print(True or True)  #True
# print(True or False)  #True
# print(False or False)  #False

# print(not True)  #False
# print(not False)  #True

# first_number = 193
# second_number = 193
# third_number = 193
# print(id(first_number))
# print(id(second_number))
# print(id(third_number))
#
# print(first_number is second_number)  #True
# print(first_number is third_number)  #True

# print(first_number == second_number)  #True
# print(first_number == 93)  #False

# print(first_number != second_number)  #False
# print(first_number != 93)  #True

# answer_1 = int(input("3+3 = :"))
# assert answer_1 == 6, "wrong answer"
#
# print("correct answer")
# print("next question" )
#
# answer_2 = int(input("3+7 = : "))
# assert answer_2 == 10, "wrong answer"
# print("well done")
# print()
#

# user_1 = input("Введіть ваше ім'я: ")
# Answer = bool(user_1)
# print("Чи ввели ім'я?:" , Answer)

# num_1 = int(input("Ведіть одне з трох чисел"))
# num_2 = int(input("Введіть одне з трьх чисел"))
# num_3 = int(input("Введіть одне з трьох числе"))
#
# total_sum = num_1 + num_2 + num_3
# assert total_sum == 100, "Неправильна відповідь ,  сама трьох числе повинна бути 100"
# print("Правильна відповідь")
# print()

var_1 = int(input("Будь ласка, введіть пароль: "))
var_2 = int(input("Введіть пароль ще раз: "))


assert var_1 == var_2, "Паролі не співпадають"
print("Пароль вірний")










