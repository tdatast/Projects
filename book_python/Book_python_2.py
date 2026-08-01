# Chapter 4
# try:
# except:
# else
# finaly:

# a = 10
# try:
#    speed = a / int(input("Enter a number: "))
# except:
#     speed = None
#
# print("Your speed =", speed)


# a = 10
# speed = a / int(input("Enter a number: ")) # ZeroDivisionError: division by zero цю помилку ми і відловлювали

# a = 10
# try:
#    speed = a / int(input("Enter a number: "))
# except ZeroDivisionError:
#     speed = None
# else:
#     print("everything good")
#
# finally:
#     print('finally')
#
# print("Your speed =", speed)

#Chapter 5
# function (Функції)

# def foo(parameter): # аргумент і параметр пишуться з однаковою назвою
#     print(parameter)
#
# argument = "hello world"
# foo(argument)
# foo('Hi')

# def foo(name, current_year=None, age=None):
#     if current_year:
#         print(current_year)
#     print('hello', name)
#
#
# foo(name='Bodya')
# foo(name='Bodya', current_year=2026)

# def foo(*numbers): # функція "args"
#     print(type(numbers))
#     for n in numbers:
#         print(n)
#
# foo(4, 5, 6, 7)

# функція len()  рахує кількість елементів у нашій послідовності

print(len([3, 4, 5, 6])) # 4 елементи в списку
print(len("Hello      o")) # 12 елементів



