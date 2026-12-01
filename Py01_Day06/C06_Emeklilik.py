#Soru 4- Kullanıcıdan cinsiyetini ve yasını alin,
#Kadın 60 yas ve uzeri Erkek 65 yas ve üzeri emekli olabilir
#cinsiyet ve yasini dikkate alarak Emekli olabirisin veya emekli olmak için ....
#yıl daha çalışmalısın yazdırın.

cinsiyet = input("Lutfen Cinsiyetinizi Giriniz (E/K) :").upper()
yas = int(input("Lutfen Yasinizi Giriniz: "))

if cinsiyet == "K":
    if yas >= 60:
        print("Emekli Olabilirsiniz..")
    else:
        print(f"Emekli olmaniz icin {60-yas} yil daha gerekli..")

elif cinsiyet == "E":
    if yas >= 65:
        print("Emekli Olabilirsiniz..")
    else:
        print(f"Emekli olmaniz icin {65-yas} yil daha gerekli..")

else:
    print("Lutfen gecerli bir cinsiyet giriniz..")