#C05_String.py

isim, soyad, yas, memleket = "ismail", "kilic", "34", "ankara"

#Verilen degiskenlerle asagidaki ifadeyi yazdiriniz
#Benim Adim Ismail 34 yasindayim ve Ankaraliyim

print(f"Benim Adim {isim} {yas} yasindayim ve {memleket}liyim") #Benim Adim ismail 34 yasindayim ve ankaraliyim

isimSoyisim = "ismail kilic"
isimSoyisim = "I" + isimSoyisim[1:7] + "K" + isimSoyisim[8:]
print(isimSoyisim)