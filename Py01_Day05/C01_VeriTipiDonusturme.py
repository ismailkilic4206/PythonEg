#C01_VeriTipiDonusturme.py

# Dairenin Alani
# Dairenin Cevresi
# Dairenin yari capi kullanicidan alinan bir dairenin alan ve cevresini hesaplayiniz
# Dairenin Alani: pi * (r**2)
# Dairenin Cevresi: pi * r *2

pi = 3.14
yariCap = int(input("Dairenin Yaricapini Giriniz: "))

daireninAlani = pi * yariCap ** 2
daireninCevresi = pi * yariCap * 2

print("Yari Capi Kullanicidan Alinan Dairenin Alani: " + str(daireninAlani) +
      "\nYari Capi Kullanicidan Alinan Dairenin Cevresi: " + str(daireninCevresi))