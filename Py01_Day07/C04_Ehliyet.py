#Soru 3- Kullanicidan yasini isteyin, 18 yas üzeeri ise "ehliyet alabilirsin" yazdırın,
# yoksa ehliyet alması için gereken yil sayısını yazdırın.

yas = int(input("Lutfen yasinizi giriniz: "))

if yas >= 18:
    print("Yasiniz ehliyet almak icin uygundur..")
else:
    print(f"Ehliyet alamazsiniz. Ehliyet almaniz icin {18 - yas} yil gerekiyor..")