###############################################
# GÖREV 1: Veri yapılarının tipleriniz inceleyiniz.
###############################################


x = 8
print(type(x))

y = 3.2
print(type(y))

z = 8j +18
print(type(z))

a = "Hello World"
print(type(a))

b = True
print(type(b))

c = 23 < 22
print(type(c))

l = [1, 2, 3, 4]
print(type(l))

d = {"Name": "Jake",
     "Age": 27,
     "Adress": "Downtown"}
print(type(d))

t = ("Machine Learning", "Data Science")
print(type(t))

s = {"Python", "Machine Learning", "Data Science"}
print(type(s))

###############################################
# GÖREV 2: Verilen string ifadenin tüm harflerini büyük harfe çeviriniz. Virgül ve nokta yerine space koyunuz, kelime kelime ayırınız.
###############################################


text = ("The goal is to turn data into information, and information into insight.")
text_upper = text.upper()
print(text_upper.split())


###############################################
# GÖREV 3: Verilen liste için aşağıdaki görevleri yapınız.
###############################################


lst = ["D", "A", "T", "A", "S", "C", "I", "E", "N", "C", "E"]

print(len(lst))

print(lst[0])
print(lst[9])

print(lst[0:4])

lst.pop(8)
print(lst)

lst.append("B")
print(lst)

lst.insert(8, "N")
print(lst)


###############################################
# GÖREV 4: Verilen sözlük yapısına aşağıdaki adımları uygulayınız.
###############################################

dict = { 'Christan' : ["America", 18],
         'Daisy' : ["England", 12],
         'Antonio' : ["Spain", 22],
         'Dante': ["Italy", 25]}

print(dict.keys())
print(dict.values())

dict["Daisy"][1] = 13
print(dict)
dict.update({"Daisy": ["England", 13]})
print(dict)

dict.update({"Ahmet": ["Turkey", 24]})
print(dict)

dict.pop("Antonio")
print(dict)


###############################################
# GÖREV 5: Arguman olarak bir liste alan, listenin içerisindeki tek ve çift sayıları ayrı listelere atıyan ve bu listeleri return eden fonskiyon yazınız.
###############################################

l = [2, 13, 18, 93, 22]
T = []
C = []

def func(l):
    for list in l:
        if list % 2 == 0:
            C.append(list)
        else:
            T.append(list)
    return C, T


C, T = func(l)

print(C)
print(T)


###############################################
# GÖREV 6: Aşağıda verilen listede mühendislik ve tıp fakülterinde dereceye giren öğrencilerin isimleri bulunmaktadır.
# Sırasıyla ilk üç öğrenci mühendislik fakültesinin başarı sırasını temsil ederken son üç öğrenci de tıp fakültesi öğrenci sırasına aittir.
# Enumarate kullanarak öğrenci derecelerini fakülte özelinde yazdırınız.
###############################################

ogrenciler = ["Ali", "Veli", "Ayşe", "Talat", "Zeynep", "Ece"]

A = []
B = []

for index, ogrenci in enumerate(ogrenciler):
    if index < 3:
        A.append(ogrenci)
    else:
        B.append(ogrenci)

for index, Aogrenci in enumerate(A, 1):
    print("Mühendislik Fakültesi " + str(index) + ". öğrencsi: " + Aogrenci)
for index, Bogrenci in enumerate(B, 1):
    print("Tıp Fakültesi " + str(index) + ". öğrencsi: " + Bogrenci)


###############################################
# GÖREV 7: Aşağıda 3 adet liste verilmiştir.
# Listelerde sırası ile bir dersin kodu, kredisi ve kontenjan bilgileri yer almaktadır.
# Zip kullanarak ders bilgilerini bastırınız.
###############################################

ders_kodları = ["CMP1005", "PSY1001", "HUK1005", "SEN2204"]
krediler = [3, 4, 2, 4]
kontejanlar = [30, 75, 150, 25]

ders_detay = list(zip(krediler,ders_kodları, kontejanlar))

for kredi, derskod, kontejan in ders_detay:
    print("Kredisi " + str(kredi) + " olan  " + derskod + " kodlu dersin kontenjanı " + str(kontejan) + " kişidir.")



###############################################
# GÖREV 8: Aşağıda 2 adet set verilmiştir.
# Sizden istenilen eğer 1. küme 2. kümeyi kapsiyor ise ortak elemanlarını eğer kapsamıyor ise 2. kümenin 1. kümeden farkını yazdıracak fonksiyonu tanımlamanız beklenmektedir.
###############################################

kume1 = set(["data", "python"])
kume2 = set(["data", "function", "qcut", "lambda", "python", "miuul"])

def kume(kume1, kume2):
    if kume1 in kume2:
        return kume1.issuperset(kume2)
    else:
        return kume2.difference(kume1)

sonuc = kume(kume1, kume2)
print(sonuc)




