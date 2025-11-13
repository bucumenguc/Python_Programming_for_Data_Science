###############################################
# GÖREV 1: List Comprehension yapısı kullanarak car_crashes verisindeki numeric değişkenlerin isimlerini büyük
#  harfe çeviriniz ve başına NUM ekleyiniz
###############################################

import seaborn as sns
import pandas as pd
pd.set_option('display.max_rows', None)
pd.set_option('display.max_columns', None)
pd.set_option('display.width', 500)

df = sns.load_dataset("car_crashes")
df.columns
df.info()

df.columns = ["NUM_" + col.upper() if df[col].dtype != "O" else col.upper() for col in df.columns]


###############################################
# GÖREV 2:   ListComprehension yapısı kullanarak car_crashes verisinde isminde "no" barındırmayan
#  değişkenlerin isimlerinin sonuna "FLAG" yazınız.
###############################################


[col + "_FLAG" if "no" not in col else col.upper() for col in df.columns]


###############################################
# GÖREV 3: ListComprehension yapısı kullanarak aşağıda verilen değişken isimlerinden FARKLI olan
#  değişkenlerin isimlerini seçiniz ve yeni bir dataframe oluşturunuz.
###############################################


og_list = ["abbrev", "no_previous"]
new_cols = [col for col in df.columns if col not in og_list ]
new_cols = df[new_cols]
new_cols.head()




##################################################
# Pandas Alıştırmalar
##################################################

import seaborn as sns
import pandas as pd

pd.set_option('display.max_rows', None)
pd.set_option('display.max_columns', None)
pd.set_option('display.width', 1000)

#########################################
# Görev 1: Seaborn kütüphanesi içerisinden Titanic veri setini tanımlayınız.
#########################################
df = sns.load_dataset("titanic") #Görev1
df.head()
df.shape # verinin büyüklüğü (891,15)


#########################################
# Görev 2: Yukarıda tanımlanan Titanic veri setindeki kadın ve erkek yolcuların sayısını bulunuz.
#########################################
df["sex"].value_counts() # Görev2

#########################################
# Görev 3: Her bir sutuna ait unique değerlerin sayısını bulunuz.
#########################################
df.nunique() # Görev3

#########################################
# Görev 4: pclass değişkeninin unique değerleri bulunuz.
#########################################
df["pclass"].nunique()

#########################################
# Görev 5:  pclass ve parch değişkenlerinin unique değerlerinin sayısını bulunuz.
#########################################
df[["pclass", "parch"]].nunique()

#########################################
# Görev 6: embarked değişkeninin tipini kontrol ediniz. Tipini category olarak değiştiriniz. Tekrar tipini kontrol ediniz.
#########################################

df["embarked"].dtype
df["embarked"] = df["embarked"].astype("category") # tipini astype ile deüiştiriyoruz
df["embarked"].dtype
df.info()

#########################################
# Görev 7: embarked değeri C olanların tüm bilgelerini gösteriniz.
#########################################

df[df["embarked"]=="C"].head(10)
df[df["embarked"] == "C"].head(10)

df[df["embarked"] != "S"].head(10)

#########################################
# Görev 9: Yaşı 30 dan küçük ve kadın olan yolcuların tüm bilgilerini gösteriniz.
#########################################
df[(df["age"] < 30) & (df["sex"] == "female")].head(10)


#########################################
# Görev 10: Fare'i 500'den büyük veya yaşı 70 den büyük yolcuların bilgilerini gösteriniz.
#########################################

df[(df["fare"] > 500) | (df["age"] > 70)].head()


#########################################
# Görev 11: Her bir değişkendeki boş değerlerin toplamını bulunuz.
#########################################

df.isnull().sum() # eksik olan sayılarının toplam sayısını verir

#########################################
# Görev 12: who değişkenini dataframe'den düşürün.
#########################################

df.drop("who", axis=1, inplace=True) # drop silmeyi sağlar
df.head()

#########################################
# Görev 13: deck değikenindeki boş değerleri deck değişkenin en çok tekrar eden değeri (mode) ile doldurunuz.
#########################################
type(df["deck"].mode())
df["deck"].mode()[0]
df.fillna({"deck": df["deck"].mode()[0]}, inplace=True) # fillna boş alanları doldur
df["deck"].isnull().sum()


#########################################
# Görev 14: age değikenindeki boş değerleri age değişkenin medyanı ile doldurun.
#########################################
df["age"].fillna(df["age"].median(),inplace=True)
df.isnull().sum()

#########################################
# Görev 15: survived değişkeninin Pclass ve Cinsiyet değişkenleri kırılımınında sum, count, mean değerlerini bulunuz.
#########################################

df.groupby(["pclass","sex"]).agg({"survived": ["sum","count","mean"]})


#########################################
# Görev 16:  30 yaşın altında olanlar 1, 30'a eşit ve üstünde olanlara 0 vericek bir fonksiyon yazınız.
# Yazdığınız fonksiyonu kullanarak titanik veri setinde age_flag adında bir değişken oluşturunuz oluşturunuz.
# (apply ve lambda yapılarını kullanınız)
#########################################

def age_30(age):
    if age < 30:
        return 1
    else:
        return 0

df["age_flag"] = df["age"].apply(lambda x : age_30(x))

#########################################
# Görev 17: Seaborn kütüphanesi içerisinden Tips veri setini tanımlayınız.
#########################################

df = sns.load_dataset("tips")
df.head()
df.shape


#########################################
# Görev 18: Time değişkeninin kategorilerine (Dinner, Lunch)
# göre total_bill  değerlerinin sum, min, max ve ortalamasını bulunuz.
#########################################

df.groupby("time").agg({"total_bill":["sum", "min", "max", "mean"]})

#########################################
# Görev 19: Günlere ve time göre total_bill değerlerinin
# sum, min, max ve ortalamasını bulunuz.
#########################################

df.groupby(["time", "day"]).agg({"total_bill":["sum", "min", "max", "mean"]})

#########################################
# Görev 20:Lunch zamanına ve kadın müşterilere ait
# total_bill ve tip  değerlerinin day'e göre toplamını, min, max ve ortalamasını bulunuz.
#########################################

df[(df["time"]=="Lunch") & (df["sex" == "Female"])].groupby(["day"]).agg({"total_bill":["sum", "min", "max", "mean"],
                                                                          "tip":["sum", "min", "max", "mean"]})

#########################################
# Görev 21: size'i 3'ten küçük, total_bill'i 10'dan büyük olan siparişlerin ortalaması nedir?
#########################################

df.loc[(df["size" < 3]) & (df["total-bill" > 10]), "total_bill"].mean()


#########################################
# Görev 22: total_bill_tip_sum adında yeni bir değişken oluşturun.
# Her bir müşterinin ödediği totalbill ve tip in toplamını versin.
#########################################


df["total_bill_tip_sum"] = df["total_bill"] + df["tip"]
df.head()


#########################################
# Görev 23: total_bill_tip_sum değişkenine göre büyükten küçüğe sıralayınız.
# ilk 30 kişiyi yeni bir dataframe'e atayınız.
#########################################

new_df = df.sort_values(by="total_bill_tip_sum", ascending=False)[:30]
new_df.shape



















