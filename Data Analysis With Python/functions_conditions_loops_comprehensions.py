###############################################
# FONKSİYONLAR, KOŞULLAR, DÖNGÜLER, COMPREHENSIONS
###############################################
# - Fonksiyonlar (Functions)
# - Koşullar (Conditions)
# - Döngüler (Loops)
# - Comprehesions


###############################################
# FONKSİYONLAR (FUNCTIONS)
###############################################

#######################
# Fonksiyon Okuryazarlığı
#######################

print("a", "b", sep="__")


#######################
# Fonksiyon Tanımlama
#######################

def calculate(y):
    print(y * 2)


calculate(5)

# iki argümanlı/parametreli bir fonksiyon tanımlayalım

def summer(arg1, arg2):
    print(arg1 + arg2)


# Sıralamanın önemi var

summer(7, 8)

summer(8, 7)

summer(arg2=8, arg1=7)


#######################
# Docstring
#######################

def summer(arg1, arg2):
    """
    Sum of two numbers
    Args:
        arg1: int, float
        arg2: int, float

    Returns:
        int, float

    """
    print(arg1 + arg2)


summer(1, 3)
# ?summer & help(summer) bu iki ayrı komutu terminale yazarsak docstringi görünteleyebiliriz



#######################
# Fonksiyonların Statement/Body Bölümü
#######################

# def function_name(parameters/arguments):
#     statements (function body)

def say_hi(string):
    print(string)
    print("hi")
    print("hello")

say_hi("miuul")

def multşplication(a, b):
    c = a * b
    print(c)

multşplication(10, 9)

# girilen değerleri bir liste içinde saklayacak fonksiyon.

list_store = []

def add_element(a, b):
    c = a * b
    list_store.append(c) # c değerini listeye ekleyecek
    print(list_store)

add_element(1, 8)
add_element(18, 8)
add_element(180, 10)



#######################
# Ön Tanımlı Argümanlar/Parametreler (Default Parameters/Arguments)
#######################

def divide(a, b):
    print(a / b)

divide(1, 2)

def divide(a, b=1): # b ön tanımlı değer aldı
    print(a / b)

divide(10)

def say_hi(string="Merhaba"):
    print(string)
    print("hi")

say_hi("Merhaba") # herhangi bir değer girilmediği zaman ön tanımlı değer aldığı için Merhaba yı otomatik olarak yazdıracak


#######################
# Ne Zaman Fonksiyon Yazma İhtiyacımız Olur?
#######################
# Bir beledeyenin sokak lambasına ait hava nem pil durumu argümanlarını kullanarak ihtiyaca göre fonksiyon yazmak

# varm, moisture, charge

(56 + 15) / 80
(17 + 45) / 70
(52 + 45) / 80

# DRY

def calculate(varm, moisture, charge):
    print((varm + moisture) / charge)

calculate(56, 15, 78) # birbirini tekrar eden durumları fonksiyon yazarak işlemde zaman kazanıyoruz



#######################
# Return: Fonksiyon Çıktılarını Girdi Olarak Kullanmak
######################

def calculate(varm, moisture, charge):
    print((varm + moisture) / charge)

# calculate(56, 15, 78) * 10

def calculate(varm, moisture, charge):
    return((varm + moisture) / charge)

calculate(56, 15, 78) * 10


def calculate(varm, moisture, charge):
    varm = varm * 2
    moisture = moisture * 2
    charge = charge * 2
    output = (varm + moisture) / charge
    return varm, moisture, charge, output


type(calculate(98, 12, 78))

varm, moisture, charge, output = calculate(98, 12, 78)



#######################
# Fonksiyon İçerisinden Fonksiyon Çağırmak
######################

def calculate(varm, moisture, charge):
    return int(((varm + moisture) / charge))

calculate(98, 12, 78) * 10

def standardization(a, p):
    return a * 10 / 100 * p * p

standardization(45, 1)

def all_calculation(varm, moisture, charge, p):
    a = calculate(varm, moisture, charge)
    b = standardization(a, p)
    print(b * 10)

all_calculation(98, 12, 78, 12)


#######################
# Lokal & Global Değişkenler (Local & Global Variables)
#######################

list_store = [1, 2] # global değişken heryerden erişebiliyoruz

def add_element(a, b):
    c = a * b            # local etki alanında sadece fonksiyon içinde çalışır
    list_store.append(c)
    print(list_store)

add_element(1, 9)

# Global Scope: Global etki alanında olan bir değişkendir ve
# programın herhangi bir bölümünden erişilebilir.

# Local Scope: Bir değişkenin veya fonksiyonun local etki alan
# tanımlandığı yerde veya daha özel bir kapsam içinde erişilebilir olduğu alandır.



###############################################
# KOŞULLAR (CONDITIONS)
###############################################

# True-False'u hatırlayalım.
1 == 1
1 == 2

#if

if 1 == 1:
    print("something")

if 1 == 2:
    print("something")

number = 11

if number == 10:
    print("number is 10")

number = 10
number = 20

def number_check(number):
    if number == 10:
        print("number is 10")

number_check(12)

#######################
# else
#######################

def number_check(number):
    if number == 10:
        print("number is 10")

number_check(12)

def number_check(number):
    if number == 10:
        print("number is 10")
    else:
        print("number is not 10")

number_check(12)

#######################
# elif
#######################

def number_check(number):
    if number > 10:
        print("greater tham 10")
    elif number < 10:
        print("less than 10")
    else:
        print("equal to 10")

number_check(12)



###############################################
# DÖNGÜLER (LOOPS)
###############################################
# for loop

students = ["John", "Mark", "Venessa", "Mariam"]

students[0]
students[1]
students[2]

for student in students:
    print(student)

for student in students:
    print(student.upper())

salaries = [1000, 2000, 3000, 4000, 5000]

for salary in salaries:
    print(salary)


for salary in salaries:
    print(int(salary*20/100 + salary)) #zam işlemi

for salary in salaries:
    print(int(salary*30/100 + salary))


# salaries listesini salary olarak geziniyoruz yenii liste salary oluyor
for salary in salaries:
    print(int(salary*50/100 + salary))

#burda da fonk tanımlanyarak salary değerlerini ve
# uygulamak istediğimiz zam oranını seçiyoruz  yeni değerler new_salary deki returnda dönmüş olacak
def new_salary(salary, rate):
    return int(salary*rate/100 + salary)

new_salary(1500, 10)
new_salary(2000, 20)

#burda da uygulanan zam oranlarını bütün listeyi ekrana yazdırıyoruz
for salary in salaries:
    print(new_salary(salary, 20))


salaries2 = [10700, 25000, 30400, 40300, 50200]

for salary in salaries2:
    print(new_salary(salary, 15))



for salary in salaries:
    if salary >= 3000:
        print(new_salary(salary, 10))
    else:
        print(new_salary(salary, 20))

#######################
# Uygulama - Mülakat Sorusu
#######################

# Amaç: Aşağıdaki şekilde string değiştiren fonksiyon yazmak istiyoruz.

# before: "hi my name is john and i am learning python"
# after: "Hi mY NaMe iS JoHn aNd i aM LeArNiNg pYtHoN"

        # 01 34 6789
range(len("miuul"))
range(0, 5)

for i in range(len("miuul")):
    print(i)

# 4 % 2 == 0
# m = "miuul"
# m[0]

def alternating(string):
    new_string = ""
    # girilen string'in index'lerinde gez.
    for string_index in range(len(string)):
        # index çift ise büyük harfe çevir.
        if string_index % 2 == 0:
            new_string += string[string_index].upper()
        # index tek ise küçük harfe çevir.
        else:
            new_string += string[string_index].lower()
    print(new_string)

alternating("miuul")


#######################
# break & continue & while
#######################


salaries = [1000, 2000, 3000, 4000, 5000]

for salary in salaries:
    if salary == 3000:
        break # döngüden çık
    print(salary)

for salary in salaries:
    if salary == 3000:
        continue # bu değeri es geç
    print(salary)

# while

number = 1
while number < 5:
    print(number)
    number += 1



#######################
# Enumerate: Otomatik Counter/Indexer ile for loop
#######################

students = ["John", "Mark", "Venessa", "Mariam"]

for student in students:
    print(student)

for index, student in enumerate(students, 1):
    print(index, student)

A = []
B = []

for index, student in enumerate(students):
    if index % 2 == 0:
        A.append(student)
    else:
        B.append(student)


#######################
# Uygulama - Mülakat Sorusu
#######################
# divide_students fonksiyonu yazınız.
# Çift indexte yer alan öğrencileri bir listeye alınız.
# Tek indexte yer alan öğrencileri başka bir listeye alınız.
# Fakat bu iki liste tek bir liste olarak return olsun.


students = ["John", "Mark", "Venessa", "Mariam"]

def divide_students(students):
    groups =[[], []]
    for index, student in enumerate(students):
        if index % 2 == 0:
            groups[0].append(student)
        else:
            groups[1].append(student)
    print(groups)
    return groups

divide_students(students)


#######################
# alternating fonksiyonunun enumerate ile yazılması
#######################

def alternating_with_enumerate(string):
    new_string = ""
    for i, letter in enumerate(string):
        if i % 2 == 0:
            new_string += letter.upper()
        else:
            new_string += letter.lower()
    print(new_string)

alternating_with_enumerate("hi my name is john and i am learning python")



#######################
# Zip
#######################

students = ["John", "Mark", "Venessa", "Mariam"]

departments = ["mathematics", "statistics", "physics", "astronomy"]

ages = [23, 30, 26, 22]

list(zip(students, departments, ages)) # bu üç farklı listeyi tek bir liste şeklinde kullanmayı amaçlar



###############################################
# lambda, map, filter, reduce
###############################################

def summer(a, b):
    return a + b

summer(1, 3) * 9

new_sum = lambda a, b: a + b  # kullan at

new_sum(4, 5)

# map
salaries = [1000, 2000, 3000, 4000, 5000]

def new_salary(x):
    return x * 20 / 100 + x

new_salary(5000)

for salary in salaries:
    print(new_salary(salary))

list(map(new_salary, salaries)) # for döngüsü yazmadan


# del new_sum
list(map(lambda x: x * 20 / 100 + x, salaries))
list(map(lambda x: x ** 2 , salaries))

# FILTER
list_store = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
list(filter(lambda x: x % 2 == 0, list_store))

# REDUCE
from functools import reduce
list_store = [1, 2, 3, 4]
reduce(lambda a, b: a + b, list_store)

