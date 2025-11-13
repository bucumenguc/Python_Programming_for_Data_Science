###############################################
# VERİ YAPILARI (DATA STRUCTURES)
###############################################
# - Veri Yapılarına Giriş ve Hızlı Özet
# - Sayılar (Numbers): int, float, complex
# - Karakter Dizileri (Strings): str
# - Boolean (TRUE-FALSE): bool
# - Liste (List)
# - Sözlük (Dictionary)
# - Demet (Tuple)
# - Set
from pygments.lexers import usd

###############################################
# Veri Yapılarına Giriş ve Hızlı Özet
##############################################

# Sayılar: integer
x = 46
type(x)

# Sayılar: float
x = 10.3
type(x)

# Sayılar: complex
x = 2j + 1
type(x)

# String
x = "Hello ai era"
type(x)

# Boolean
True
False
type(True)
5 == 4
3 == 3
type(3 == 2)

# Liste
x = ["btc", "eth", "xrp"]
type(x)

# Sözlük (dictionary)
x = {"name": "Peter", "Age": 36} # key ve value değerlerinden oluşur
type(x)

# Tuple
x = ("python", "ml", "ds") # listeye göre normal parantezle oluşturulur.
type(x)

# Set
x = {"python", "ml", "ds"} # setlerde sözlükten ziyade iki nokta üst üste yok ve süslü parentez var ve value yok
type(x)

# Not: Liste, tuple, set ve dictionary veri yapıları aynı zamanda
# Python Collections (Arrays) olarak geçmektedir.

###############################################
# Sayılar (Numbers): int, float, complex
###############################################

a = 5
b = 10.5

a * 3
a / 7
a * b / 10
a ** 2      # kare alma işlemi

#######################
# Tipleri değiştirmek
#######################

int(b)
float(a)

int(a * b / 10)

c = a * b / 10

int(c)

###############################################
# Karakter Dizileri (Strings)
##############################################


print("John")
print('John')

"John"
name = "John"
name = 'John'

#######################
# Çok Satırlı Karakter Dizileri
#######################

"""Veri Yapıları: Hızlı Özet, 
Sayılar (Numbers): int, float, complex, 
Karakter Dizileri (Strings): str, 
List, Dictionary, Tuple, Set, 
Boolean (TRUE-FALSE): bool"""

long_str = """Veri Yapıları: Hızlı Özet, 
Sayılar (Numbers): int, float, complex, 
Karakter Dizileri (Strings): str, 
List, Dictionary, Tuple, Set, 
Boolean (TRUE-FALSE): bool"""

#######################
# Karakter Dizilerinin Elemanlarına Erişmek
#######################

name
name[0]
name[2]
name[3]

#######################
# Karakter Dizilerinde Slice İşlemi
#######################

name[0:2] # iki hariç 0 dahil 2 ye kadar git
long_str[0:10]

#######################
# String İçerisinde Karakter Sorgulamak
#######################

long_str

"veri" in long_str # veri içinde mi False

"Veri" in long_str # True

"bool" in long_str

# /n bir satır aşağı geçtiğini ifade eder

###############################################
# String (Karakter Dizisi) Metodları
###############################################

dir(int) # integer ile ilgili kullanılabilecek metotlar listeler

dir(str) # string ile ilgili kullanılabilecek metotları listeler

#######################
# len
#######################

# len içerisine yazılan ifadenin boyutunu verir.
name = "John"
type(name)
type(len) # len fonksiyondur

len(name)
len("vahitkeskin")
len("miuul")

# metotlar classlar içinde tanımlanır



#######################
# upper() & lower(): küçük-büyük dönüşümleri
#######################

"miuul".upper()
"MIUUL".lower()

#type(upper) çalışmaz çünkü class içerisinde tanımlandığı için metot sınıfına girer
#type(upper())


#######################
# replace: karakter değiştirir
#######################

hi = "Hello AI Era"
hi.replace("l", "p")

#######################
# split: böler
#######################

"Hello AI Era".split()

#######################
# strip: kırpar
#######################

" ofofo".strip() # boşluklara göre kırpar
"ofofo".strip("o") # kırpma işlmeini o lara göre yapar çıktı:


#######################
# capitalize: ilk harfi büyütür
#######################

"foo".capitalize()

dir("foo")

"foo".startswith("f")


###############################################
# Liste (List)
###############################################

# - Değiştirilebilir
# - Sıralıdır. Index işlemleri yapılabilir.
# - Kapsayıcıdır.

notes = [1, 2, 3, 4]
type(notes)

names = ["a", "b", "c"]

not_nam = [1, 2, 3, "a", "b", True, [1, 2, 3]]

not_nam[0]
not_nam[5]
not_nam[6]
not_nam[6][1]  # listenin içerisndeki listede ki elemana erişiyoruz

type(not_nam[6])
type(not_nam[6][1])

notes[0] = 99
notes[0] # yeni değeri 99

not_nam[0:4] # 1 dan 4 e kadar getirir 4 dahil değil


###############################################
# Liste Metodları (List Methods)
###############################################

dir(notes)

#######################
# len: builtin python fonksiyonu, boyut bilgisi.
#######################

len(notes)
len(not_nam)

#######################
# append: eleman ekler
#######################

notes
notes.append(100)

#######################
# pop: indexe göre siler
#######################

notes.pop(0)

#######################
# insert: indexe ekler
#######################

notes.insert(2, 99)



###############################################
# Sözlük (Dictonary)
###############################################

# Değiştirilebilir.
# Sırasız. (3.7 sonra sıralı.)
# Kapsayıcı.

# key-value

dictionary = {"REG": "Regression",
              "LOG": "Logistic Regression",
              "CART": "Classification and Reg"}

dictionary["REG"]


dictionary = {"REG": ["RMSE", 10], # value kısmına bir liste girdim
              "LOG": ["MSE", 20],
              "CART": ["SSE", 30]}

dictionary = {"REG": 10,
              "LOG": 20,
              "CART": 30}

dictionary["CART"][1]

#######################
# Key Sorgulama
#######################

"REG" in dictionary


#######################
# Key'e Göre Value'ya Erişmek
#######################

dictionary["REG"]
dictionary.get("REG") # get metodu ile de erişebiliriz


#######################
# Value Değiştirmek
#######################

dictionary["REG"] = ["YSA", 10]


#######################
# Tüm Key'lere Erişmek
#######################

dictionary.keys()

#######################
# Tüm Value'lara Erişmek
#######################

dictionary.values()


#######################
# Tüm Çiftleri Tuple Halinde Listeye Çevirme
#######################

dictionary.items()

#######################
# Key-Value Değerini Güncellemek
#######################

dictionary.update({"REG": 11})

#######################
# Yeni Key-Value Eklemek
#######################

dictionary.update({"RF": 10}) # yoksa ekler varsa yeniden atama işlemi yapar



###############################################
# Demet (Tuple)
###############################################

# - Değiştirilemez.
# - Sıralıdır. elemanlarına erişelebilir
# - Kapsayıcıdır. birden fazla veri yapısını bulundurur

t = ("john", "mark", 1, 2)
type(t)

t[0]
t[0:3]

t[0] = 99 # hata verir

t = list(t) # eğer değiştirmek istersek ilk olarak list eye çeviriyoruz
t[0] = 99
t = tuple(t) # sonra tekrar tuple a çevirdik

###############################################
# Set
###############################################

# - Değiştirilebilir.
# - Sırasız + Eşsizdir.
# - Kapsayıcıdır.

#######################
# difference(): İki kümenin farkı
#######################

set1 = set([1, 3, 5])
set2 = set([1, 2, 3])

#set1 de olup set2 de olmayanlar
set1.difference(set2)
set1 - set2

#set2 de olup set1 de olmayanlar
set2.difference(set1)
set2 - set1

#######################
# symmetric_difference(): İki kümede de birbirlerine göre olmayanlar
#######################

set1.symmetric_difference(set2)
set2.symmetric_difference(set1)

#######################
# intersection(): İki kümenin kesişimi
#######################

set1 = set([1, 3, 5])
set2 = set([1, 2, 3])

set1.intersection(set2)
set2.intersection(set1)

set1 & set2

#######################
# union(): İki kümenin birleşimi
#######################

set1.union(set2)
set2.union(set1)

#######################
# isdisjoint(): İki kümenin kesişimi boş mu?  başında is varsa true yada false çıktısı verir
#######################

set1 = set([7, 8, 9])
set2 = set([5, 6, 7, 8, 9, 10])

set1.isdisjoint(set2)
set2.isdisjoint(set1)

#######################
# isdisjoint(): Bir küme diğer kümenin alt kümesi mi?
#######################

set1.isdisjoint(set2)
set2.isdisjoint(set1)

#######################
# issuperset(): Bir küme diğer kümeyi kapsıyor mu?
#######################

set2.issuperset(set1)
set1.issuperset(set2)
