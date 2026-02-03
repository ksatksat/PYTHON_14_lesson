import time
for i in range(10):
    print('\r',i+1,end="")
    time.sleep(1)

'''in many ways, modules in Python are similar to namespaces in C#, 
like using System;. Here's how they compare and differ:

Python Modules and C# Namespaces: Similarities
Purpose:
Both serve to organize and group related functionalities 
(functions, classes, variables, etc.) to avoid 
naming conflicts and to make code reusable.

Importing/Using:

In Python, you use import to include a module.
In C#, you use using to reference a namespace.
Accessing Members:

Python: Use module_name.member_name. For example, math.sqrt(4).
C#: Use namespace_name.class_name.member_name. For example, System.Math.Sqrt(4).'''

# Get the current time in seconds since the epoch
current_time = time.time()
print(f"Current time (in seconds since epoch): {current_time}")

# Sleep for 2 seconds
print("Sleeping for 2 seconds...")
time.sleep(2)
print("Woke up!")

# Get the local time as a structured object
local_time = time.localtime()
print(f"Local time: {local_time}")

# Format the time as a readable string
formatted_time = time.strftime("%Y-%m-%d %H:%M:%S", local_time)
print(f"Formatted time: {formatted_time}")

import math

result = math.sqrt(16)  # Access sqrt function from math module
print(result)  # Output: 4.0

'''
using System;

class Program
{
    static void Main()
    {
        double result = Math.Sqrt(16); // Access Sqrt method from Math class in System namespace
        Console.WriteLine(result); // Output: 4
    }
}
'''
import random
y=random.randint(0,100)
z=random.randint(0,100)
x=random.randint(1,3)
print(f"Position of Game Object is: {x}, {y}, {z}")

'''Решаем задачу. Если возникают трудности подскажите. Сколько
у нас вариантов развития событий? 2
Значит нам надо сгенерировать число в каких границах? От 1 до
2
А потом что мы используем чтобы выполнить то или иное
действие? Условный оператор.
'''

import random
r_int = random.randint(1,2)
first_num = int(input("Enter fist number : "))
second_num = int(input("Enter second number : "))
if r_int==1:
    print(f"Addition result: {first_num+second_num}")
else:
    print(f"Multiplication result: {first_num*second_num}")
'''Напишите программу, которая будет выводить загрузочную
строку в виде символов «#» и «.». Общее количество символов
10.
Каждую секунду добавляется одна «решетка» вместо одной
«точки». Пример вывода показан на слайде.
В данной задаче мы используем новый метод вывода строк,
который мы видели с вами в прошлом примере. Давайте
разберемся, как это работает!
end и \ r позволяет нам полностью стереть строку, тем самым
вывод будет идти все время в одной и той же строке. Загрузку
имитируем тем, что с каждым новым циклом количество решеток
увеличивается, а количество точек уменьшается.
'''
import time
for i in range(10):
    print("\r[", "#"*(i+1),"." * (10-(i+1)),"]",end="")
    time.sleep(1)
'''Перейдем к основной части занятия и познакомимся с
возможностью обрабатывать исключения в программе.
Рассмотрим пример 1 программы с ошибкой. Предположим, мы
совершили опечатку и написали неправильно имя модуля при
вызове его функции. Тогда при запуске программы возникнет
ошибка, которая показана на слайде. И программа не будет
работать. Ошибка имеет имя – “NameError”. И на следующем
слайде посмотрим, как ее обработать.
Обработка ошибки происходит с помощью операторов try и
except. Первый из них открывает тело, в котором можно
попробовать исполнить функцию/программу, которая
предположительно может вызвать ошибку. Второй оператор
открывает тело, в котором будет исполняться альтернативная
программа. Важно обратить внимание, что второй оператор в
качестве аргумента имеет имя предполагаемой ошибки без
скобок и кавычек.
'''
error_msg = "Вы допустили синтаксическую ошибку: tiame.sleep(1)"
import time
for i in range(10):
    print('\r', i + 1, end="")
    try:
        #syntaxis error added by purpoise
        tiame.sleep(1)
    except NameError:
        print(f" Error: {error_msg}")
        time.sleep(1)
'''Напишите функцию, которая будет складывать значения с
одинаковыми индексами из двух списков одинаковой длины.
Списки в шаблоне.
При решении задачи используйте метод try и вывод ошибки при
помощи except.
'''
first_list = [1,2,3,'123']
second_list = [1,1,1,234]
third_list = [1,1,1,1]
for i in range(len(first_list)):
    try:
        third_list[i] = first_list[i] + second_list[i]
    except TypeError:
        print("An error occured!")
        third_list[i] = str(first_list[i]) + str(second_list[i])
print(third_list)
'''Переходим к работе с файлами. Иногда во время работы
программы возникает необходимость сохранить данные из нее в
файл, например, чтобы передать эти данные в другую
программу. Научимся выполнять такие действия в Python. Этапы
необходимые при работе с файлами в Python представлены на
слайде. Пример записи и чтения приведены в дневнике. В
каждом из случаев используется функция open().
Данная функция возвращает объект файла, а соответственно у
файлов есть класс с методами. У функции есть два важных
аргумента:
1) путь до открываемого файла;
2) способ открытия файла: ‘r’ – открытие на чтение, ‘w’ –
открытие на запись (позволяет создавать новые файлы в
указанной директории с указанным именем); ‘+’ - открытие на
чтение и запись.
Важно – закрывать файл после работы с ним, чтобы результат
работы с ним можно было отследить в другой программе,
например в блокноте.'''
msg = open("msgToPrint.txt", "r")
msg_to_print = msg.read()
msg.close()
print(msg_to_print)
'''Теперь, давайте разберёмся, как записывать данный в файл и
пройдемся по шагам.
f = open('text.txt', 'w'): Эта строка открывает файл с именем
'text.txt' в режиме записи ('w'). Если файл не существует, он
будет создан. Переменная f теперь ссылается на открытый файл.
for index in range(10):: Этот цикл for выполняется 10 раз, и
переменная index принимает значения от 0 до 9 (включительно).
f.write(str(index) + '\ n'): Здесь происходит запись данных в файл.
str(index) преобразует текущее значение index в строку, и затем
к этой строке добавляется символ новой строки ('\ n'). Затем
полученная строка записывается в файл.
f.close(): Эта строка закрывает файл. После этой строки доступ к
файлу закрывается, и операции записи больше не будут
выполнены.
Итак, в результате выполнения этого кода в файле 'text.txt'
будет записана последовательность чисел от 0 до 9, каждое
число на новой строке.'''
file_created_by_python = open("thisFileWasCreatedByPython.txt", "w")
for index in range(10):
    file_created_by_python.write(str(index) + "\n")
file_created_by_python.close()
'''Также, мы можем работать с файлами удобнее!
Для этого мы можем использовать With. Этот метод позволяет
открывать файл, выполнять какие-либо операции с ним, и затем
автоматически закрывать файл, даже если происходит ошибка.
Посмотрите на примере, всё также как и в прошлых примерах,
только всё это мы делаем в одну строчку и в специальном для
этого методе.'''
with open("thisFileWasCreatedByPython.txt", "r") as file:
    content = file.read()
    print(content)
'''Напишите программу, которая запрашивает у пользователя имя
и возраст, а затем записывает эти данные в файл 'user_info.txt'.
Каждая запись должна быть на новой строке, и данные должны
быть разделены запятой.'''
with open("user_info.txt","w") as f:
    name = input("Please enter your name - example 'Bob' : ")
    age = input("Please enter your age - example 13 : ")
    f.write("Name: " + name + ", Age: " + age + "\n")
'''Напишите программу, которая считывает данные из файла
'user_info.txt' и выводит их на экран.'''
with open("user_info.txt","r") as f:
    userInfo = f.read()
    print(f"This is content of file that was created by Python called user_info : <[ {userInfo} ]>")
'''Для того чтобы узнать текущее время при помощи библиотеки
используем следующее. С данными времени мы можем
производить арифметические операции.'''
'''Напиши программу, которая измеряет время выполнения
определенной операции. Например, измерь время, требуемое
для создания списка чисел от 1 до 1 миллиона с использованием
цикла.
Подсказка: Чтобы создать список, вспомните функцию list()
'''
import time
#starting time
start_time = time.time()
#created a list from 1 to 1m
numbers = list(range(1,1000001))
#ending time, we found out time spent for list creation
end_time = time.time()
#calculate and output results
execution_time = end_time - start_time
print(f"This is the time that was spent for creation of list starts from 1 to 1000000 : {execution_time} seconds was spent")
'''Напиши программу, которая при каждом запуске записывает
текущее время в файл 'time_log.txt'. Каждая запись должна быть
на новой строке.
'''
import time
current_time = time.time()
with open("time_log.txt","a") as f:
    f.write(str(current_time) + "\n")
print("Current time was written to file : time_log.txt.")