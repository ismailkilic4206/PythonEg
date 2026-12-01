#C02_String.py

isim = "Ismail"
soyad = "Kilic"
yas = "34"

tanitma = "Adim: " + isim + ", " + "Soyadim: " + soyad + ", " + "Yasim: " + yas
print(tanitma) #Adim: Ismail, Soyadim: Kilic, Yasim: 34

print(len(tanitma)) #39
print(tanitma[11]) #l
print(tanitma[6:12]) #Ismail
print(tanitma[:12])
print(tanitma[14:]) #Soyadim: Kilic, Yasim: 34
print(tanitma[10:35:2])