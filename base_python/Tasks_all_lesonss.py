# L 1
# Task 1

first_name = "Bohdan"
user_age =  25

print(first_name)
print(user_age)

# Task 2

var_1 = type("sport")
var_2 = type(92)

print(var_1)
print(var_2)

# Task 3

favorite_movie_name = "Blade Runner 2049"
print(favorite_movie_name)

# L 2
# Task 1

var_1 = int(input("Введіть перше число: "))
var_2 = int(input("Ведіть друге число: "))

print(var_1)
print(var_2)

# Task 2

price = float(input("Введіть ціну на товар: "))
discount_percent = float(input("Введіть знижку на товар: "))
discount = (price * discount_percent / 100)
final_price = price - (price * discount_percent / 100)
print("Ціна із знижкою: ", final_price)

# Task 3

number_1 = int(input("Enter first number: "))
number_2 = int(input("Enter second number: "))
number_3 = int(input("Enter third number: "))

sum_1 = number_1 + number_2
final_result = number_3 * (number_1 + number_2)
print(final_result)

# L 3
# Task 1

var_1 = input("Enter text: ")
new_var = bool(var_1)
print(new_var)

# task 2

number_1 = input("enter first number: ")
number_2 = input("enter second number: ")
new_var = bool(int(number_1 > number_2))

print(new_var)

# task 3

var_1 = input("Enter your password: ")
password_2 = "admin"


assert var_1 == password_2, "Доступ заборонено"

print("Пароль вірний")

# L 4
# task 1

ago = int(input("Enter your age: "))
if ago >= 18:
    print("correctly")
else:
    print("incorrectly")

# task 2

number = int(input("Введіть число: "))

if number > 100:
    print("Велике число")
else:
    print("Мале число")

# task 3

var_1 = input("Введіть таємне слово: ")

if var_1 == "паляниця":
    print("Свій")
else:
    print("Чужий")

# l 5
# task 1

list_friends = input("Напишіть ім'я ваших трьох друзів: ")
list_friends = list_friends.split()
new_list = input("Напишіть ще одного друга: " )
list_friends.append(new_list)
print(list_friends)

# task 2

list_items = ["Milk", "Orange", "Tomato"]
bought_items = input("Напишіть продукт який ви вже купили: ")
list_items.remove(bought_items)
print(list_items)

bought_items = input("Напишіть продукт який ви вже купили: ")
list_items.remove(bought_items)
print(list_items)

bought_items = input("Напишіть продукт який ви вже купили: ")
list_items.remove(bought_items)
print(list_items)

print("Вітаю, ви все придбали!")

# task 3

list_marks = [10, 11, 8, 9, 7]
count_marks = len(list_marks)
print("кількість оцінок у списку: ", count_marks)
total_sum = sum(list_marks)
print("їхня загальна сума: ", total_sum)

# L 6
# task 1

var_1 = input("Enter your name: ")
for v in var_1:
    print(v)

# task 2

numbers = [3, 2, 4, 4, 2, 8]
var_2 = []
for n in numbers:
    result = n * 2
    var_2.append(result)

print("Список чисел помножених на 2: ", var_2)

# task 3

list_numbers = [-5, 3, -2, 8, 0]
for l in list_numbers:
    if l > 0:
     print(l)

# L 7
# task 1

counter = 0
while counter < 5:
    counter = counter + 1
    print(counter)

# task 2

while True:
    var_1 = input("Enter words: ")

    if var_1 == "стоп":
        break

    print(var_1)

# task 3

var_1 = 0
number = "7"

while var_1 < 3:
    your_try = input("Вгадайте число: ")
    if your_try == number:
        print("Ви вгадали число!")
    else:
        print("Невірна спроба.")

    var_1 = var_1 + 1
