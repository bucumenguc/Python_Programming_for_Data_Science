#############################################
# PANDAS
#############################################

# Pandas Series
# Veri Okuma (Reading Data)
# Veriye Hızlı Bakış (Quick Look at Data)
# Pandas'ta Seçim İşlemleri (Selection in Pandas)
# Toplulaştırma ve Gruplama (Aggregation & Grouping)
# Apply ve Lambda
# Birleştirme (Join) İşlemleri

#############################################
# Pandas Series
#############################################
import pandas as pd

s = pd.Series([10, 77, 12, 4, 5]) #listeyi pandas serisine çevirdi
type(s)
s.index # çıktı : Out[8]: RangeIndex(start=0, stop=5, step=1)
s.dtype
s.size
s.ndim
s.values
type(s.values)
s.head(3) # İLK 3 DEĞERİ GETİRİR
s.tail(3) # SON 3 DEĞERİ GETİRİR

#############################################
# Veri Okuma (Reading Data)
#############################################
import pandas as pd

df = pd.read_csv("../datasets/advertising.csv")
df.head()
# pandas cheatsheet aramasıyla pandastaki kullanılan yaygın
# metotları bulabiliriz



#############################################
# Veriye Hızlı Bakış (Quick Look at Data)
#############################################
import pandas as pd
import seaborn as sns

df = sns.load_dataset("titanic")
df.head() # veriyi getirir
df.tail() # sondan değerlere göz atabiliriz
df.shape # boyut bilgisi
df.info() # detaylı bilgi almak istersek
df.columns
df.index
df.describe().T
df.isnull().values.any() # en az bir tane eksiklik var mı TRUE DÖNERSE EKSİK DEĞER VAR
df.isnull().sum() # Her bir değişkende kaç eksik değer olduğunu gösterir
df["sex"].head() # bir değişkeni seçtik ve ilk beş değerini gösterdik
df["sex"].value_counts()  # bu kategorik değişkende kaç değer var onu gösterir

# objectlerde bir kategorik değişkendir



#############################################
# Pandas'ta Seçim İşlemleri (Selection in Pandas)
#############################################

import pandas as pd
import seaborn as sns
df = sns.load_dataset("titanic")
df.head()

df.index
df[0:13] # 0 dan 13 e kadar ki verileri getirdi 13 hariç
df.drop(0, axis=0).head() # satırdaki 0 ıncı İndexi silmiş oldu

delete_indexes = [1, 2, 3, 5, 7]
df.drop(delete_indexes, axis=0).head() # yukarıda yazdığımız index değerlerini silmiş oldu

#KALICI BİR İŞLEM DEĞİL

# df = df.drop(delete_indexes, axis=0)
# df.drop(delete_indexes, axis=0, inplace=True) SİLME İŞLEMİNİN KALICI OLMASINI İSTİYORSAM inplace i KULLANABİLİRİM

#######################
# Değişkeni Indexe Çevirmek
#######################

# BİR DEĞİŞKEN SEÇME
df["age"].head()
df.age.head()

df.index = df["age"]

df.drop("age", axis=1).head()
df.drop("age", axis=1, inplace=True)
df.head()


#######################
# Indexi Değişkene Çevirmek
#######################

df.index

df["age"] = df.index

df.head()
df.drop("age", axis=1, inplace=True)

df.reset_index().head()
df = df.reset_index()
df.head()


#######################
# Değişkenler Üzerinde İşlemler
#######################

import pandas as pd
import seaborn as sns

pd.set_option("display.max_columns", None) # çıktıdaki 3 noktadan kurtulmak
df = sns.load_dataset("titanic")
df.head()

"age" in df # değişken veri setinde var mı

# Deişken seçme
df["age"].head()
df.age.head()

df["age"].head()
type(df["age"].head()) # çıktı: pandas.core.series.Series

df[["age"]].head()
type(df[["age"]].head()) # çıktı: pandas.core.frame.DataFrame

df[["age", "alive"]]

col_names = ["age", "adult_male", "alive"]
df[col_names]

df["age2"] = df["age"]**2
df["age3"] = df["age"] / df["age2"]

df.drop("age3", axis=1).head()

df.drop(col_names , axis=1).head()

df.loc[:, ~df.columns.str.contains("age")].head() # yaş hariç bütün değişkenleri getir



#######################
# iloc & loc
#######################
import pandas as pd
import seaborn as sns

pd.set_option('display.max_columns', None)
df = sns.load_dataset("titanic")
df.head()


# iloc: integer based selection
df.iloc[0:3]  # Burda 0 dan 3 ekadar ama 3 dahil değil
df.iloc[0:0]


# loc: label based selection
df.loc[0:3]  # yazılanı direk seçer ve getirir. 0 dan 3 e kadar diiyorsa 3 ü de dahil edir


df.iloc[0:3, "age"] # hata verir iloc bizden aralık ister
df.iloc[0:3, 0:3]

df.loc[0:3, "age"] #hata vermez age değerlerini getirir

col_names = ["age", "embarked", "alive"]
df.loc[0:3, col_names]


#######################
# Koşullu Seçim (Conditional Selection)
#######################
import pandas as pd
import seaborn as sns
pd.set_option('display.max_columns', None)
df = sns.load_dataset("titanic")
df.head()

# Yaşı elliden büyük olanlara erişmek istiyorum
df[df["age"] > 50].head()
df[df["age"] > 50]["age"].count() # 50 den büyük olan kaç kişi var

df.loc[df["age"] > 50, ["age","class"]].head() # yaşı elliden büyük olan sınıf ve yaşları getirdik

# yaşı 50 den büyük ve kadın olanlar
df.loc[(df["age"] > 50) & (df["sex"] == "male") , ["age","class"]].head()

df["embark_town"].value_counts()

df_new = df.loc[(df["age"] > 50)
       & (df["sex"] == "male")
       & ((df["embark_town"] == "Cherbourg") | (df["embark_town"] == "Southampton")),
       ["age", "class", "embark_town"]]

df_new["embark_town"].value_counts()