###########################################
 # Numbers ve Strings Dizileri
###########################################

print("Hello World")
print(9)
9.2

type(9)
type(9.2)
type("Burcu")

###########################################
 # Atamalar ve Değişkenler
###########################################

a = 9
a
b = "hello ai era"
b
c = 10
a * c
a * 10
d = a - c
d

###########################################
 # Virtual Environment ve Package Managment
###########################################

# Sanal ortamların listelenmesi
# conda env list

# Sanal ortam oluşturma kendi isteğimize göre
# conda create -n myenv

# Sanal ortamı aktif etme
# conda activate myenv

# Yüklü paketlerin listelenmesi
# conda list

# Paket yükleme
# conda install numpy

# Aynı anda birden fazla paket yükleme
# conda install numpy scipy pandas

# Paket silme
# conda remove package_name

# Belirli bir versiyona göre paket yükleme
# conda install numpy=1.20.1

# Paket yükseltme
# conda upgrade conda / numpy

# Tüm paketlerin yükseltilmesi
# conda upgrade -all

# pip: pypi (python package index) paket yönetim aracı

# Paket yükleme:
# pip install paket_Adi

# Paket yükleme versiyona göre:
# pip install pandas==1.2.1

# Bulunan paketleri çalışma arkadaşına kolay bir şekilde göndermek için dosya oluşturma
# conda env export > environment.yaml

#Sıfırdan bir proje oluşturacam ve sadece bende paketlerin olduğu dosya var. Bunu da consoldan baştan ayağa kaldırıyorum bu sanal ortamı
# var olan ortamı tekrardan oluşturmuş olduk
# conda env create -f environment.yaml
